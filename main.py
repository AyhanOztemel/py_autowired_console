# main.py
import os
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))
#Default = 0 (kapalı)
#os.environ["DI_DEBUG"] = "0"  # Production için 0
#os.environ["DI_DEBUG"] = "1"  # debug için 1
from autowired.py_autowired import auto_inject

from registe.register import container
class Controller:
    def __init__(self):
        # İsim eşleşmesi: servicetype → ServiceType, repo → Repo, helper → Helper
        self.service_instance = None   # SINGLETON → ImplementationType enjekte edilir
        self.repo_instance = None      # SCOPED → RepoImpl enjekte edilir
        self.helper_instance = None    # TRANSIENT → Helper enjekte edilir
        self.logic_instance=None
        self.mogic_instance=None
        self.logic_fogic_instance=None
        self.logic_Fogic_instance=None
        
        print("controller init--->self.logic_Fogic_instance-->id:",id(self.logic_Fogic_instance))
        print("controller init--->self.logic_fogic_instance-->id:",id(self.logic_fogic_instance))
        print("controller init--->self.service_instance-->id:",id(self.service_instance))
        print("controller init--->self.repo_instance---->id:",id(self.repo_instance))
        print("controller init--->self.helper_instance-->id:",id(self.helper_instance))
        print("controller init--->self.logic_instance--->id:",id(self.logic_instance))
        print("controller init--->self.mogic_instance--->id:",id(self.mogic_instance))
       
        self.logic_fogic_instance.logic_control()
        self.logic_fogic_instance.logic_control_2()
        self.logic_fogic_instance.logic_fogic_control()
        self.logic_fogic_instance.logic_fogic_control_2()
        #self.logic_Fogic_instance.logic_control()#---> instance oluşmasına rağmen method çalışmıyor hata veriyor
        #self.logic_Fogic_instance.logic_control_2()#--->instance oluşmasına rağmen method çalışmıyor hata veriyor
        # Eager injection sayesinde burada None değildir:
        self.service_instance.run("py_autowired çalıştı")
        print(self.repo_instance.fetch())
        self.helper_instance.assist()
        self.logic_instance.logic_control()
        self.mogic_instance.logic_control()
     

# 2) Otomatik kablolama (örnek oluşturmadan önce)
auto_inject(container)

# 3)Scoped örnek:Top_Level Statement---> scope’ta RepoImpl
#c6,c10,c11,c12 top-level  statement olduğu için same id so same instance
print("-------------------Test 1111---------------------------------")
c6 = Controller()
print("c6 self.repo_instance----->id:",id(c6.repo_instance))
c10 = Controller()
print("c10 self.repo_instance----->id:",id(c10.repo_instance))
print("----------------------------------------------------------")

# 4-1) Scoped örnek: with ---->  scope’ta RepoImpl 
print("------------------Test 2222------------------------------------")
with container.create_scope():
    c1 = Controller()
    c2 = Controller()    
    print("SINGLETON same? ",
          id(c1.service_instance) == id(c2.service_instance))  # True
    print(id(c1.service_instance),id(c2.service_instance))
    print("SCOPED same?    ",
          id(c1.repo_instance) == id(c2.repo_instance))       # True
    print("c1 self.repo_instance----->id:",id(c1.repo_instance),"   c2 self.repo_instance----->id:",id(c2.repo_instance))
    print("TRANSIENT same? ",
          id(c1.helper_instance) == id(c2.helper_instance))   # False
    print(id(c1.helper_instance),id(c2.helper_instance))
print("----------------------------------------------------------")
print("------------------Test 3333-----------------------------------")   
# 4-2) Scoped örnek: with ---->  scope’ta RepoImpl 
with container.create_scope():
    
    c3 = Controller()
    c4 = Controller()
    print("SCOPED same?    ",
          id(c3.repo_instance) == id(c4.repo_instance))       # True
    print("c3 self.repo_instance----->id:",id(c3.repo_instance),"   c4 self.repo_instance----->id:",id(c4.repo_instance))
print("----------------------------------------------------------")
# 3-2) Scoped örnek: function  ---->  scope’ta RepoImpl
print("------------------Test 4444-----------------------------------")
#c7,c8,c9,c13,c14,c15,c16 same id so same instance
def scope():   
    c7 = Controller()
    print("c7 repo_instance----->id:",id(c7.repo_instance))
    c8 = Controller()
    print("c8 repo_instance----->id:",id(c8.repo_instance))
    c9 = Controller()
    print("c9 repo_instance----->id:",id(c9.repo_instance))
    def scope2():
        
        c13 = Controller()
        print("c13 repo_instance----->id:",id(c13.repo_instance))
        c14 = Controller()
        print("c14 repo_instance----->id:",id(c14.repo_instance))
        c15 = Controller()
        print("c15 repo_instance----->id:",id(c15.repo_instance))
    scope2()
scope()
print("----------------------------------------------------------")
# 3)Scoped örnek:Top_Level Statement---> scope’ta RepoImpl
#c11,c12,c6,c10 top-level  statement olduğu için same id so same instance
print("-------------------Test 5555---------------------------------")
c11 = Controller()
print("c11 self.repo_instance----->id:",id(c11.repo_instance))
c12 = Controller()
print("c12 self.repo_instance----->id:",id(c12.repo_instance))
print("----------------------------------------------------------")
