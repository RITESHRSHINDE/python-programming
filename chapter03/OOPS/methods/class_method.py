class university:
     
     collage = 'viit baramati' # class viriable

     @classmethod
     def change(cls,name):
        cls.name = name

university.change("vidya pratishthan Baramati")

print(university.collage)