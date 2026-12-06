#HanoiGame
from abc import ABC, abstractmethod


class GameState(ABC):
    @abstractmethod
    def start(self, game: 'HanoiGame') -> None:
        pass

    @abstractmethod
    def step(self, game: 'HanoiGame') -> None:
        pass

    @abstractmethod
    def reset(self, game: 'HanoiGame') -> None:
        pass


class IdleState(GameState):
    def start(self, game: 'HanoiGame') -> None:
        print(f'Запуск головоломки для {game.num_disks} дисков...')
        game.generate_moves(game.num_disks, 0, 2, 1)
        game.set_state(SolvingState())

    def step(self, game: 'HanoiGame') -> None:
        print('Игра ещё не запущена. Сначала вызовите start().')

    def reset(self, game: 'HanoiGame') -> None:
        print('Башни уже находятся в исходном состоянии.')


class SolvingState(GameState):
    def start(self, game: 'HanoiGame') -> None:
        print('Решение уже запущено.')

    def step(self, game: 'HanoiGame') -> None:
        if not game.moves:
            game.set_state(CompletedState())
            return

        source, target = game.moves.pop(0)
        disk = game.towers[source].pop()
        game.towers[target].append(disk)
        game.step_count += 1

        print(f'Шаг {game.step_count}: диск {disk} со стержня {source + 1} -> на стержень {target + 1}')
        game.display_towers()

        if not game.moves:
            game.set_state(CompletedState())

    def reset(self, game: 'HanoiGame') -> None:
        print('Сброс текущей партии...')
        game.init_towers()
        game.set_state(IdleState())


class CompletedState(GameState):
    def start(self, game: 'HanoiGame') -> None:
        print('Головоломка уже решена. Выполните reset(), чтобы начать заново.')

    def step(self, game: 'HanoiGame') -> None:
        print('Все диски уже перенесены на целевой стержень.')

    def reset(self, game: 'HanoiGame') -> None:
        print('Перезапуск игры...')
        game.init_towers()
        game.set_state(IdleState())


class HanoiGame:
    def __init__(self, num_disks: int = 3) -> None:
        self.num_disks = num_disks
        self.towers: list[list[int]] = []
        self.moves: list[tuple[int, int]] = []
        self.step_count = 0
        self._state: GameState = IdleState()
        self.init_towers()

    def init_towers(self) -> None:
        self.towers = [list(range(self.num_disks, 0, -1)), [], []]
        self.moves = []
        self.step_count = 0

    def set_state(self, state: GameState) -> None:
        self._state = state

    def generate_moves(self, n: int, source: int, target: int, auxiliary: int) -> None:
        if n == 1:
            self.moves.append((source, target))
            return
        self.generate_moves(n - 1, source, auxiliary, target)
        self.moves.append((source, target))
        self.generate_moves(n - 1, auxiliary, target, source)

    def start(self) -> None:
        self._state.start(self)

    def step(self) -> None:
        self._state.step(self)

    def reset(self) -> None:
        self._state.reset(self)

    def is_completed(self) -> bool:
        return isinstance(self._state, CompletedState)

    def display_towers(self) -> None:
        for i, tower in enumerate(self.towers, start=1):
            print(f'  Стержень {i}: {tower}')
        print()


if __name__ == '__main__':
    game = HanoiGame(num_disks=3)
    game.display_towers()

    game.step()
    game.start()

    while not game.is_completed():
        game.step()

    game.step()
    game.reset()
