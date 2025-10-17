import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Add:", np.add(a, b))  
#Add: [5 7 9]

print("All non-zero:", np.all(a))  
# All non-zero: True (since all elements in `a` are non-zero)

print("Greater:", np.greater(b, a))  
# ➤ Greater: [ True  True  True]

print("Greater equal:", np.greater_equal(b, a))  
# ➤ Greater equal: [ True  True  True]

print("Less:", np.less(a, b))  
# ➤ Less: [ True  True  True]

print("Less equal:", np.less_equal(a, b))  
# ➤ Less equal: [ True  True  True]

print("Equal:", np.equal(a, b))  
# ➤ Equal: [False False False]

print("All close:", np.allclose(a, [1, 2, 3]))  
# ➤ All close: True (element-wise comparison with tolerance)

print("Zeros:", np.zeros(3))  
# ➤ Zeros: [0. 0. 0.]

print("Ones:", np.ones(3))  
# ➤ Ones: [1. 1. 1.]

print("Linspace:", np.linspace(0, 1, 5))  
# ➤ Linspace: [0.   0.25 0.5  0.75 1.  ]

print("To list:", a.tolist())  
# ➤ To list: [1, 2, 3]
