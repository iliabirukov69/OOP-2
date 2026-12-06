#Builder
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class CPU:
    model: str
    cores: int
    frequency_ghz: float

    def __str__(self) -> str:
        return f'{self.model} ({self.cores} ядер, {self.frequency_ghz} ГГц)'


@dataclass
class RAM:
    capacity_gb: int
    memory_type: str
    frequency_mhz: int

    def __str__(self) -> str:
        return f'{self.capacity_gb} ГБ {self.memory_type} ({self.frequency_mhz} МГц)'


@dataclass
class Storage:
    capacity_gb: int
    drive_type: str

    def __str__(self) -> str:
        return f'{self.capacity_gb} ГБ {self.drive_type}'


@dataclass
class GPU:
    model: str
    vram_gb: int

    def __str__(self) -> str:
        return f'{self.model} ({self.vram_gb} ГБ)'


@dataclass
class Computer:
    cpu: CPU | None = None
    ram: RAM | None = None
    storage: Storage | None = None
    gpu: GPU | None = None
    extras: list[str] = field(default_factory=list)

    def show_specs(self) -> None:
        print('Конфигурация ПК:')
        if self.cpu:
            print(f'  Процессор: {self.cpu}')
        if self.ram:
            print(f'  ОЗУ: {self.ram}')
        if self.storage:
            print(f'  Накопитель: {self.storage}')
        if self.gpu:
            print(f'  Видеокарта: {self.gpu}')
        if self.extras:
            print(f'  Дополнительно: {", ".join(self.extras)}')


class ComputerBuilder(ABC):
    @abstractmethod
    def reset(self) -> None:
        pass

    @abstractmethod
    def set_cpu(self) -> None:
        pass

    @abstractmethod
    def set_ram(self) -> None:
        pass

    @abstractmethod
    def set_storage(self) -> None:
        pass

    @abstractmethod
    def set_gpu(self) -> None:
        pass

    @abstractmethod
    def add_extras(self) -> None:
        pass

    @abstractmethod
    def get_result(self) -> Computer:
        pass


class OfficeComputerBuilder(ComputerBuilder):
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._computer = Computer()

    def set_cpu(self) -> None:
        self._computer.cpu = CPU('Intel Core i3-13100', 4, 3.4)

    def set_ram(self) -> None:
        self._computer.ram = RAM(16, 'DDR4', 3200)

    def set_storage(self) -> None:
        self._computer.storage = Storage(512, 'NVMe SSD')

    def set_gpu(self) -> None:
        self._computer.gpu = None

    def add_extras(self) -> None:
        self._computer.extras.append('Встроенный Wi-Fi модуль')

    def get_result(self) -> Computer:
        product = self._computer
        self.reset()
        return product


class GamingComputerBuilder(ComputerBuilder):
    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self._computer = Computer()

    def set_cpu(self) -> None:
        self._computer.cpu = CPU('AMD Ryzen 7 7800X3D', 8, 4.2)

    def set_ram(self) -> None:
        self._computer.ram = RAM(32, 'DDR5', 6000)

    def set_storage(self) -> None:
        self._computer.storage = Storage(2048, 'PCIe 4.0 SSD')

    def set_gpu(self) -> None:
        self._computer.gpu = GPU('NVIDIA GeForce RTX 4080', 16)

    def add_extras(self) -> None:
        self._computer.extras.extend(['Жидкостное охлаждение', 'RGB-подсветка'])

    def get_result(self) -> Computer:
        product = self._computer
        self.reset()
        return product


class Director:
    def __init__(self) -> None:
        self._builder: ComputerBuilder | None = None

    def set_builder(self, builder: ComputerBuilder) -> None:
        self._builder = builder

    def build_minimal_pc(self) -> Computer:
        if self._builder is None:
            raise ValueError('Строитель не назначен')
        self._builder.reset()
        self._builder.set_cpu()
        self._builder.set_ram()
        self._builder.set_storage()
        return self._builder.get_result()

    def build_full_pc(self) -> Computer:
        if self._builder is None:
            raise ValueError('Строитель не назначен')
        self._builder.reset()
        self._builder.set_cpu()
        self._builder.set_ram()
        self._builder.set_storage()
        self._builder.set_gpu()
        self._builder.add_extras()
        return self._builder.get_result()


if __name__ == '__main__':
    director = Director()

    office_builder = OfficeComputerBuilder()
    director.set_builder(office_builder)
    office_pc = director.build_minimal_pc()
    office_pc.show_specs()

    print()

    gaming_builder = GamingComputerBuilder()
    director.set_builder(gaming_builder)
    gaming_pc = director.build_full_pc()
    gaming_pc.show_specs()
