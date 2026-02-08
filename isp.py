from abc import ABC, abstractmethod


class IPrinter(ABC):
    @abstractmethod
    def print(self, content):
        pass


class IScanner(ABC):
    @abstractmethod
    def scan(self, content):
        pass


class IFax(ABC):
    @abstractmethod
    def fax(self, content):
        pass


class AllInOnePrinter(IPrinter, IScanner, IFax):
    def print(self, content):
        print("Printing:", content)

    def scan(self, content):
        print("Scanning:", content)

    def fax(self, content):
        print("Faxing:", content)


class BasicPrinter(IPrinter):
    def print(self, content):
        print("Printing:", content)


printer = BasicPrinter()
printer.print("Hello ISP")