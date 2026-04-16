from hashi.geometry import TriangularIntersectionRule

instances_small = [(((2, 0), (4, 2)), ((3, 0), (3, 2))),
             (((2, 1), (4, 1)), ((3, 0), (3, 2))),
             (((2, 1), (4, 1)), ((2, 0), (4, 2)))  # intersection of all three is (3, 1)
             ]

instances_large = [(((1, 1), (4, 4)), ((3, 1), (3, 4)))]

def test(instances):
    rule = TriangularIntersectionRule()

    for (e1, e2) in instances:
        rule.add_bridge(e1)
        print(rule.blocked_coordinates)
        print(rule.bridge_valid(e2))
        rule.remove_bridge(e1)
        print(rule.bridge_valid(e2))

        

test(instances_large)