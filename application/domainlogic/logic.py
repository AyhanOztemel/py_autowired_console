from abc import ABC, abstractmethod

class ILogic(ABC):
    @abstractmethod
    def logic_control(self) -> str:
        raise NotImplementedError

class Logic(ILogic):
    def __init__(self):
        print("Logic Implementation ctor")
    def logic_control(self) -> str:
        print("logic_control method çalıştı")

class Abs_Mogic(ABC):
    @abstractmethod
    def logic_control(self) -> str:
        raise NotImplementedError
    
class Mogic(Abs_Mogic):
    def __init__(self):
        print("--->mogic Implementation ctor")
    def logic_control(self) -> str:
        print("--->mogic_control method çalıştı")

class ABS_Logic_Fogic(ABC):
    @abstractmethod
    def logic_control(self) -> str:
        raise NotImplementedError
   

class Logic_Fogic(ABS_Logic_Fogic):
    def __init__(self):
        print("Logic_Fogic Implementation ctor")

    def logic_control(self) -> str:
        print("logic_fogic_control method çalıştı")
    def logic_control_2(self) -> str:
        print("logic_fogic_2 control method çalıştı")

    def logic_fogic_control(self) -> str:
        print("logic__Fogic_3 control method çalıştı")
    def logic_fogic_control_2(self) -> str:
        print("logic__Fogic_4 control method çalıştı")
