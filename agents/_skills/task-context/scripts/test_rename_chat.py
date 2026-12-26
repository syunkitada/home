import runpy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


parent_task_folder = runpy.run_path(
    str(Path(__file__).with_name("rename-chat.py"))
)["parent_task_folder"]


class ParentTaskFolderTest(unittest.TestCase):
    def setUp(self):
        temporary = self.enterContext(TemporaryDirectory())
        self.project = Path(temporary) / "project"
        self.parent = self.project / "_tasks" / "20261225_example-2"
        self.child = self.parent / "_tasks" / "01_child"
        self.child.mkdir(parents=True)
        for folder in (self.project, self.parent, self.child):
            for filename in ("task.md", "context.md"):
                (folder / filename).touch()

    def test_dated_parent_in_default_task_root_without_task_record(self):
        for filename in ("task.md", "context.md"):
            (self.project / filename).unlink()
        self.assertEqual(parent_task_folder(self.parent), self.parent)

    def test_child_resolves_to_parent_with_suffix(self):
        self.assertEqual(parent_task_folder(self.child), self.parent)

    def test_child_sequence_beyond_two_digits(self):
        for number in (100, 1000, 10000000, 20261226):
            with self.subTest(number=number):
                child = self.child.rename(self.child.with_name(f"{number}_child"))
                self.child = child
                (self.parent / "task.md").write_text(
                    f"## TODO\n\n- [ ] Work ([detail](./_tasks/{child.name}/task.md))\n"
                )
                self.assertEqual(parent_task_folder(child), self.parent)

    def test_date_shaped_child_under_a_custom_task_root(self):
        parent = self.parent.rename(self.project / "custom-task")
        child = parent / "_tasks" / self.child.name
        child = child.rename(child.with_name("20261226_child"))
        (parent / "task.md").write_text(
            f"## TODO\n\n- [x] Work ([detail](_tasks/{child.name}/task.md))\n"
        )
        self.assertEqual(parent_task_folder(child), parent)

    def test_date_shaped_child_under_custom_parent_without_todo_link(self):
        parent = self.parent.rename(self.project / "custom-task")
        child = parent / "_tasks" / "01_child"
        child = child.rename(child.with_name("20261226_child"))
        (parent / "task.md").write_text("## TODO\n\n- [ ] Another task\n")
        self.assertEqual(parent_task_folder(child), parent)

    def test_child_with_incomplete_parent_record_is_rejected(self):
        for filename in ("task.md", "context.md"):
            with self.subTest(filename=filename):
                path = self.parent / filename
                path.unlink()
                try:
                    with self.assertRaisesRegex(ValueError, "parent task folder"):
                        parent_task_folder(self.child)
                finally:
                    path.touch()

    def test_large_child_with_incomplete_parent_record_is_rejected(self):
        child = self.child.rename(self.child.with_name("20261226_child"))
        (self.parent / "context.md").unlink()
        with self.assertRaisesRegex(ValueError, "parent task folder"):
            parent_task_folder(child)

    def test_ambiguous_parent_requires_explicit_path(self):
        project = self.project.rename(self.project.with_name("20261224_project"))
        task = project / "_tasks" / self.parent.name
        with self.assertRaisesRegex(ValueError, "--parent-folder"):
            parent_task_folder(task)
        self.assertEqual(parent_task_folder(task, explicit_parent=True), task)

    def test_link_outside_parent_todo_does_not_resolve_ambiguity(self):
        child = self.child.rename(self.child.with_name("20261226_child"))
        (self.parent / "task.md").write_text(
            f"## TODO\n\n## History\n\n- [x] Work ([detail](./_tasks/{child.name}/task.md))\n"
        )
        with self.assertRaisesRegex(ValueError, "--parent-folder"):
            parent_task_folder(child)

    def test_date_shaped_child_under_incomplete_custom_parent_is_rejected(self):
        parent = self.parent.rename(self.project / "custom-task")
        child = parent / "_tasks" / self.child.name
        child = child.rename(child.with_name("20261226_child"))
        for filename in ("task.md", "context.md"):
            with self.subTest(filename=filename):
                path = parent / filename
                path.unlink()
                try:
                    with self.assertRaisesRegex(ValueError, "parent task folder"):
                        parent_task_folder(child)
                finally:
                    path.touch()

    def test_non_task_directory_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "task folder"):
            parent_task_folder(self.child.parent)


if __name__ == "__main__":
    unittest.main()
