# with open("Old.zip", "rb") as f:
#     content = f.read()
    
#     with open("New.zip", "wb") as e:
#         e.write(content)

# Take a folder and zip it


def hideFolder():
    import zipfile
    import os

    folder = input("Folder to zip >>> ")
    d_loc = input('Location of picture to hide in >>> ')
    n_zip = folder + ".zip"
    
    with zipfile.ZipFile(n_zip, 'w') as z:
        for root, _, files in os.walk(folder):
            for file in files:
                z.write(os.path.join(root, file))

    with open(d_loc, 'ab') as f:
        with open(n_zip, 'rb') as z:
            f.write(z.read())

    os.remove(n_zip)

    print("Done!")

def getHiddenFolder():
    import zipfile
    import os

    file = input("File to get hidden folder from >>> ")
    n_folder = input("Name of new folder >>> ")
    with open(file, 'rb') as f:
        content = f.read()
        offset = content.index(bytes.fromhex('FFD9'))
        f.seek(offset + 2)

        with open("temp.zip", 'wb') as z:
            z.write(f.read())

    with zipfile.ZipFile("temp.zip", 'r') as z:
        z.extractall(n_folder)

    os.remove("temp.zip")
    print(f"Folder extracted as {n_folder}")


def main():
    # hideFolder()
    getHiddenFolder()


if __name__ == "__main__":
    main()