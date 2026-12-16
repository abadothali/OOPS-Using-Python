# case 2 : Docstring and __doc__ attributes.

# Class -
class A:
    "learning coding.."
    age = 25
    print(age)
    print(__doc__)

# Output: 
# 25
# learnig coding..

"""
(#) important -
-> Python class block is executable. it's can run without object.
-> when write code in function (def) block, then need to object for access.
-> Python executes everything inside the class body top-to-bottom the moment the class is defined.
-> here 'learning coding' , it's 'docstring'. we can acces it using '__doc' attributes.

"""