import sys

sys.path.append("package1")
sys.path.append("package2")

from mypackage.module2 import hello
from mypackage.module1 import welcome

hello()
welcome()