from binToImage import binToStr, imgToBin

# f = open("words_alpha.txt", "r")
# print("To end please press CTLR+Z and hit Enter.")
# binToImg(f.read())
# print("Image saved at 'binary_image.png'")
# f.close()

path = input("Image Path: ")
print("Starting...")
Words = binToStr(imgToBin(path))
# print(f"\n------------------------------\n{Words}\n------------------------------\n")
print("\n", "-"*30, f"\n{Words}\n", "-"*30, "\n")
print(f"Number of Characters Extracted from '{path}': {len(Words)}")
with open("words.txt", 'a', encoding='utf-8') as f:
    f.write(Words)