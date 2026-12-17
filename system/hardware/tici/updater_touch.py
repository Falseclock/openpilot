"""Keep the last in-contact position when legacy Raylib loses it on lift."""
import runpy
import sys


def adapt_touch(rl):
  position = rl.get_touch_position
  last = {}

  def get_position(slot):
    pos = position(slot)
    if rl.is_mouse_button_pressed(slot):
      last.pop(slot, None)
    if rl.is_mouse_button_released(slot):
      previous = last.pop(slot, None)
      if previous is not None and pos.x == -1 and pos.y == -1:
        return previous
    elif rl.is_mouse_button_down(slot):
      last[slot] = pos
    else:
      last.pop(slot, None)
    return pos

  rl.get_touch_position = get_position


if __name__ == "__main__":
  import pyray
  adapt_touch(pyray)
  sys.argv.pop(0)
  runpy.run_path(sys.argv[0], run_name="__main__")
