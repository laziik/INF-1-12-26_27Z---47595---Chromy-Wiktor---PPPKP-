class Comparator:
    def is_equal(self, a, b):
        return a == b

    def is_greater(self, a, b):
        return a > b

    def is_less(self, a, b):
        return a < b

    def is_between(self, value, lower, upper):
        return lower <= value <= upper

    def compare(self, a, b):
        if a > b:
            return "greater"
        if b > a:
            return "less"
        if a == b:
            return "equal"

    def are_all_equal(self, values):
        return len(set(values)) <= 1

    def max_of_three(self, a, b, c):
        return max(a,b,c)