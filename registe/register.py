import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from autowired.ioc_container import Container
from application.domainlogic.logic import ILogic,Abs_Mogic,ABS_Logic_Fogic
from application.abstracts.service_interface import IService
from repository.repo import IRepo
from common.helper import IHelper
##import sys
##from pathlib import Path
##print(Path(__file__))              # .../proje/application/main.py
##print(Path(__file__).parent)       # .../proje/application
##print(Path(__file__).parent.parent)# .../proje

container = Container()
# Kayıt — sadece SOYUT
container = Container(strict_interfaces=False)  # True yaparsan somut kayda izin vermez
container.register_singleton(IService)   # → Service otomatik bulunur
container.register_scoped(IRepo)         # → RepoImpl otomatik bulunur
container.register_transient(IHelper)    # → Helper otomatik bulunur
container.register_scoped(ILogic)        # → Logic otomatik bulunur
container.register_scoped(Abs_Mogic)        # → Mogic otomatik bulunur
container.register_singleton(ABS_Logic_Fogic)
