import datetime

def get_chinese_zodiac(year):
    animals = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
    elements = ["Metal", "Water", "Wood", "Fire", "Earth"]
    # 1924 was a Wood Rat year
    animal = animals[(year - 1924) % 12]
    element = elements[((year - 1924) // 2) % 5]
    return f"{element} {animal}"

def get_numerology(name, dob):
    # Life Path
    def reduce(n):
        while n > 9 and n not in [11, 22, 33]:
            n = sum(int(d) for d in str(n))
        return n
    
    lp = reduce(reduce(dob.day) + reduce(dob.month) + reduce(dob.year))
    
    # Expression (Simplified Pythagorean)
    val_map = {'AJS':1, 'BKT':2, 'CLU':3, 'DMV':4, 'ENW':5, 'FOX':6, 'GPY':7, 'HQZ':8, 'IR':9}
    name_clean = "".join(filter(str.isalpha, name.upper()))
    exp_score = sum(next(v for k,v in val_map.items() if c in k) for c in name_clean)
    
    return lp, reduce(exp_score)