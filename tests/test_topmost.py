import unittest

from main import AvatarEditorApp

_UNSET = object()


class FakeWindow:
    def __init__(self, topmost):
        self.topmost = topmost
        self.changes = []

    def attributes(self, option, value=_UNSET):
        if option != "-topmost":
            raise AssertionError(f"unexpected option: {option}")
        if value is _UNSET:
            return self.topmost

        self.topmost = value
        self.changes.append(value)


class TopmostDialogGuardTests(unittest.TestCase):
    def test_restores_the_previous_topmost_state(self):
        for initial_state in (False, True):
            with self.subTest(initial_state=initial_state):
                window = FakeWindow(initial_state)

                with AvatarEditorApp._temporarily_disable_topmost(window):
                    self.assertFalse(window.topmost)

                self.assertIs(window.topmost, initial_state)
                self.assertEqual(window.changes, [False, initial_state])

    def test_restores_the_previous_state_when_the_dialog_raises(self):
        window = FakeWindow(False)

        with (
            self.assertRaisesRegex(RuntimeError, "dialog failed"),
            AvatarEditorApp._temporarily_disable_topmost(window),
        ):
            raise RuntimeError("dialog failed")

        self.assertFalse(window.topmost)
        self.assertEqual(window.changes, [False, False])


if __name__ == "__main__":
    unittest.main()
