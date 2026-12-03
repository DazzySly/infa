word1 = input("Первое слово: ")
word2 = input("Второе слово: ")

print(word1, "и", word2)

temp = word1
word1 = word2
word2 = temp

print(word1, "и", word2)
