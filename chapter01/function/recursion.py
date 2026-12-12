#  Recursion 

# recursion is a programming technique where 
# a function calls itself either directly or
# indirectly to solve a problem.
# it  is commonly used for:

#  when a function calls itself repetedly.
# ---------> inter-related to LOOPs

def func(hi):
  if type(hi) == str:
    print("hii")
    return 1
  elif type(hi) == int:
    print("12435463")
    return 2
  else:
    print("hello")


func('h')