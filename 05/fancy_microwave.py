from collections.abc import Callable

from tools.logger import DebugLogger as logger

class Button:
    def __init__(self, label: str) -> None:
        self.label = label
        self.press = self._pick_action()

    def __hash__(self) -> int:
        return hash(self.label)

    def _pick_action(self) -> Callable[[int], int]:
        label = self.label[1:-1]
        if label == 'oct':
            return lambda x: int(oct(x)[2:])
        if label == 'bksp':
            return lambda x: int(str(x)[:-1] or '0')
        if label.isnumeric():
            return lambda x: x * 10 + int(label)
        if label.startswith('*'):
            return lambda x: x * int(label[1:])
        if label.startswith('/'):
            return lambda x: x // int(label[1:])
        if label.find('->') != -1:
            a,b = label.split('->', maxsplit=1)
            assert(a.isnumeric() and b.isnumeric())
            return lambda x: int(str(x).replace(a, b))
        logger.error(label)
        assert(False)

class Microwave:
    def __init__(self, buttons: list[Button], value=0):
        self.buttons: dict[str, Button] = { b.label: b for b in buttons }
        self.value: int = value

    def __hash__(self) -> int:
        return self.value
    
    def press(self, button: Button) -> int:
        print(self.value, button.label)
        self.value = self.buttons[button.label].press(self.value)
        return self.value

def main():
    test_button()
    test_microwave()

def test_button():
    b = Button('[oct]')
    logger.info(b.press(8))

    b = Button('[bksp]')
    val = 42
    while val > 0:
        val = b.press(val)
        logger.info(val)

    b = Button('[4]')
    logger.info(b.press(123))

    b = Button('[*3]')
    logger.info(b.press(7))

    b = Button('[/5]')
    logger.info(b.press(21))

    b = Button('[1->2]')
    logger.info(b.press(1314))

def test_microwave():
    button_str = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    buttons = [ Button(button) for button in button_str.split(' ') ]
    microwave = Microwave(buttons)
    logger.info(microwave.value)
    
    for button in buttons:
        logger.info(microwave.press(button))
    
    for button in buttons:
        logger.info(microwave.press(button))

if __name__ == '__main__':
    main()
