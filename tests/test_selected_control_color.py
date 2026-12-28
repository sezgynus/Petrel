"""Focused header controls and preview buttons share one visible fill."""
import unittest
from unittest.mock import call

from petrel.features.notifications.store import Notification
from petrel.ui.theme import SELECTED_CONTROL_COLOR
from test_capabilities import display, snapshot
import test_mmu_ui
from test_notification_view import NotificationDisplay


class SelectedControlColorTests(unittest.TestCase):
    def assert_fill(self, lcd, color, *area):
        fills = [c for c in lcd.draw_rectangle.call_args_list
                 if c.args[0] == 1 and c.args[2:] == area]
        self.assertEqual(fills, [call(1, color, *area)])

    def test_header_back(self):
        view = display(snapshot())
        for selected, color in ((True, SELECTED_CONTROL_COLOR), (False, view.lcd.Color_Bg_Blue)):
            with self.subTest(selected=selected):
                view.lcd.draw_rectangle.reset_mock()
                view._draw_header_back(selected)
                self.assert_fill(view.lcd, color, 4, 3, 27, 26)

    def test_preview_buttons(self):
        view = display(snapshot())
        view.checkkey = view.FilePreview
        areas = ((20, 314, 126, 356), (146, 314, 252, 356))
        for choice in (0, 1):
            with self.subTest(choice=choice):
                view._preview_choice = choice
                view.lcd.draw_rectangle.reset_mock()
                view._preview_buttons()
                self.assert_fill(view.lcd, SELECTED_CONTROL_COLOR, *areas[choice])
                self.assert_fill(view.lcd, view.lcd.Color_Bg_Black, *areas[1 - choice])

    def test_notification_bell(self):
        view = NotificationDisplay()
        view.notifications.publish(Notification('test', 'due', 'Maintenance due'))
        for focus, color in ((view.checkkey, SELECTED_CONTROL_COLOR), (None, view.lcd.Color_Bg_Blue)):
            with self.subTest(focus=focus):
                view._notification_focus = focus
                view.lcd.draw_rectangle.reset_mock()
                view._draw_notification_control()
                self.assert_fill(view.lcd, color, 168, 2, 192, 27)

    def test_mmu_back(self):
        view, _ = test_mmu_ui.MMUUITests().make()
        self.assert_fill(view.lcd, SELECTED_CONTROL_COLOR, 4, 3, 27, 26)
        view.lcd.draw_rectangle.reset_mock()
        view._mmu_selection = 1
        view.Draw_MMU_Menu()
        self.assert_fill(view.lcd, 0x2966, 4, 3, 27, 26)


if __name__ == '__main__':
    unittest.main()
