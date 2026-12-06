#Decorator
from abc import ABC, abstractmethod
from dataclasses import dataclass


class BaseRectangle(ABC):
    @abstractmethod
    def draw(self) -> list[str]:
        
        pass

    def show(self) -> None:
        print('\n'.join(self.draw()))


@dataclass
class Rectangle(BaseRectangle):
    width: int = 12
    height: int = 4

    def draw(self) -> list[str]:
        top = '┌' + '─' * self.width + '┐'
        middle = '│' + ' ' * self.width + '│'
        bottom = '└' + '─' * self.width + '┘'
        return [top] + [middle] * self.height + [bottom]


class RectangleDecorator(BaseRectangle):
    def __init__(self, rectangle: BaseRectangle) -> None:
        self._rectangle = rectangle

    def _add_border(
        self,
        left: str,
        right: str,
        horizontal: str,
        top_left: str,
        top_right: str,
        bottom_left: str,
        bottom_right: str,
    ) -> list[str]:
        inner_lines = self._rectangle.draw()
        if not inner_lines:
            return []

        inner_width = len(inner_lines[0])
        width = inner_width + 2

        top = f'{top_left}{horizontal * width}{top_right}'
        bottom = f'{bottom_left}{horizontal * width}{bottom_right}'
        inside = [f'{left} {line} {right}' for line in inner_lines]

        return [top, *inside, bottom]


class RoundedRectangleDecorator(RectangleDecorator):
    def draw(self) -> list[str]:
        return self._add_border('│', '│', '─', '╭', '╮', '╰', '╯')


class HashRectangleDecorator(RectangleDecorator):
    def draw(self) -> list[str]:
        return self._add_border('#', '#', '#', '#', '#', '#', '#')


class TildeRectangleDecorator(RectangleDecorator):
    def draw(self) -> list[str]:
        return self._add_border(':', ':', '~', '+', '+', '+', '+')


if __name__ == '__main__':
    rectangle: BaseRectangle = Rectangle(12, 4)
    rectangle = RoundedRectangleDecorator(rectangle)
    rectangle = HashRectangleDecorator(rectangle)
    rectangle = TildeRectangleDecorator(rectangle)
    rectangle.show()

