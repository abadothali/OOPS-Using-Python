# CASE 3: Constructor Overwrites.

# Class:
class A:
    def __init__(self):
        name = "monirul"
        print(name)

    def __init__(self):
        name = "Abul"
        print(name)


# Object:
obj = A()

# Output:
# Abul

"""
(#) Note: We can understand like this.
-> Variable reassignment:
    a = 20
    a = 40      # Overwrites 20
    print(a)    # Output: 40

-> Last constructor always run.
"""


