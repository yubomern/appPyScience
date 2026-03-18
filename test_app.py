from app import compute_mean , compute_std 

def test_mean ():
    assert compute_mean ([1,2,3]) == 2.0 


def test_std () :
    res = compute_std([1,2,3])
    assert  round(res , 2) == 0.82 
    