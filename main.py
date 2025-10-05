class Next:
    def __init__(self, next_num):
        self.next_num = next_num
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.next_num:
            result = 2**self.current
            self.current += 1
            return result
        else:
            raise StopIteration

for num in Next(26):
    print(num)
