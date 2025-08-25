class Time:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    def __eq__(self, other):
        return (self.hours == other.hours and 
                self.minutes == other.minutes and 
                self.seconds == other.seconds)
    def eq(self, other):
        return self.__eq__(other)
    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"
t1 = Time(10, 30, 45)
t2 = Time(10, 30, 45)
t3 = Time(12, 15, 20)
print(f"t1 == t2 ? {t1 == t2}")   
print(f"t1 == t3 ? {t1 == t3}")   
print(f"t1.eq(t2) ? {t1.eq(t2)}") 
print(f"t1.eq(t3) ? {t1.eq(t3)}") 
