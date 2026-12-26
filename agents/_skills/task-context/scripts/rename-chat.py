"""Name the current Codex chat after its parent task folder."""

import argparse
import json
import os
from pathlib import Path
import queue
import re
import subprocess
import threading
import time


def rename_chat(thread_id, name):
    process = subprocess.Popen(
        ["codex", "app-server", "--listen", "stdio://"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
    )
    responses = queue.Queue()

    def read_messages():
        for line in process.stdout:
            responses.put(line)
        responses.put(None)

    threading.Thread(target=read_messages, daemon=True).start()

    def send(message):
        print(json.dumps(message), file=process.stdin, flush=True)

    def request(request_id, method, params):
        send({"id": request_id, "method": method, "params": params})
        deadline = time.monotonic() + 10
        while True:
            line = responses.get(timeout=max(0, deadline - time.monotonic()))
            if line is None:
                raise RuntimeError(f"{method}: App Server closed the connection")
            response = json.loads(line)
            if response.get("id") != request_id:
                continue
            if "error" in response:
                error = response["error"]["message"].replace(thread_id, "<current thread>")
                raise RuntimeError(f"{method}: {error}")
            return response["result"]

    try:
        request(1, "initialize", {"clientInfo": {"name": "task_context", "version": "1.0.0"}})
        send({"method": "initialized"})
        params = {"threadId": thread_id}
        before = request(2, "thread/read", params)["thread"]
        if before["id"] != thread_id:
            raise RuntimeError("App Server returned a different thread")
        if before.get("name") != name:
            request(3, "thread/name/set", {**params, "name": name})
        after = request(4, "thread/read", params)["thread"]
        if after["id"] != thread_id or after.get("name") != name:
            raise RuntimeError("Could not verify the chat name")
    finally:
        process.terminate()
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def is_task_folder(folder):
    return all((folder / filename).is_file() for filename in ("task.md", "context.md"))


def parent_task_folder(path, *, explicit_parent=False):
    folder = path.expanduser().resolve()
    if not is_task_folder(folder):
        raise ValueError("the task folder must contain task.md and context.md")
    if explicit_parent or folder.parent.name != "_tasks":
        return folder

    parent = folder.parent.parent
    if not re.fullmatch(r"[0-9]{2,}_.+", folder.name):
        return folder

    if re.fullmatch(r"[0-9]{8}_.+", folder.name):
        dated_parent = re.fullmatch(r"[0-9]{8}_.+", parent.name)
        has_parent_record = any(
            (parent / filename).is_file() for filename in ("task.md", "context.md")
        )
        if (dated_parent or has_parent_record) and not is_task_folder(parent):
            raise ValueError("the parent task folder must contain task.md and context.md")
        if not (parent / "task.md").is_file():
            return folder
        child_link = re.escape(f"_tasks/{folder.name}/task.md")
        parent_record = (parent / "task.md").read_text(encoding="utf-8")
        todo = re.split(r"(?m)^## TODO[ \t]*$", parent_record, maxsplit=1)
        if len(todo) == 2:
            items = re.split(r"(?m)^#{1,2} ", todo[1], maxsplit=1)[0]
            if re.search(rf"(?m)^- \[.\] .*\]\((?:\./)?{child_link}\)", items):
                if not is_task_folder(parent):
                    raise ValueError("the parent task folder must contain task.md and context.md")
                return parent
        if not dated_parent:
            return parent
        raise ValueError("ambiguous task folder; pass the parent path with --parent-folder")

    if not is_task_folder(parent):
        raise ValueError("the parent task folder must contain task.md and context.md")
    return parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task_folder", type=Path, help="Path to a parent or child task folder")
    parser.add_argument("--parent-folder", action="store_true", help="Treat the supplied path as the parent task")
    args = parser.parse_args()
    try:
        folder = parent_task_folder(args.task_folder, explicit_parent=args.parent_folder)
    except (ValueError, OSError, RuntimeError) as error:
        parser.error(str(error))
    thread_id = os.environ.get("CODEX_THREAD_ID")
    if not thread_id:
        parser.error("CODEX_THREAD_ID is missing; run from the target Codex conversation")
    try:
        rename_chat(thread_id, folder.name)
    except queue.Empty:
        parser.exit(1, "Timed out waiting for App Server; the chat name could not be verified.\n")
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(folder.name)


if __name__ == "__main__":
    main()
