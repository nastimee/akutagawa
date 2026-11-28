class Computer:
    def __init__(self):
        self.cpu = None          # процессор
        self.ram = None          # оперативная память
        self.storage = None      # накопитель
        self.gpu = None          # видеокарта
        self.parts = []          # комплектующие

    def __str__(self):
        return (f"Компьютер: процессор={self.cpu}, память={self.ram}, "
                f"накопитель={self.storage}, видеокарта={self.gpu}, "
                f"комплектующие={self.parts}")


class ComputerBuilder:
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self, cpu):
        self.computer.cpu = cpu
        return self

    def set_ram(self, ram):
        self.computer.ram = ram
        return self

    def set_storage(self, storage):
        self.computer.storage = storage
        return self

    def set_gpu(self, gpu):
        self.computer.gpu = gpu
        return self

    def add_parts(self, parts):
        self.computer.parts.extend(parts)
        return self

    def build(self):
        return self.computer


pc = (ComputerBuilder()
      .set_cpu("Intel Core i5")
      .set_ram("16 ГБ")
      .set_storage("SSD 512 ГБ")
      .set_gpu("NVIDIA RTX 4060")
      .add_parts(["Блок питания", "Кулер", "Корпус"])
      .build())
print(pc)
