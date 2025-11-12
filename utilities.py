import os 

# A function the get the extension of the file enter by the client.
def getextension(filename):
    if len(filename) < 1:
        return ''
    
    extension = ''
    for i in range(len(filename) - 1, 0, -1):
        extension += filename[i]
        if filename[i] == '.':
            break
    extension = extension[::-1]
    return extension


#  A function to retrieve the file name from the shared file url.
def getfilename(url):
    if len(url) < 1:
        return ''
    filename = ''
    for i in range(len(url) - 1, 0, -1):
        if url[i] == '\\':
            break
        filename += url[i]
    filename = filename[::-1]
    return filename



# A function to get all the related files from the remote shared directories. 
def findfiles(filename, path=None):
    if path is not None:
        network_path = r""+path
    else:
        network_path = r"\\DESKTOP-959EHU6\Users\HP\Documents\Doc"
    extension = getextension(filename)
    found = []
    #search for files with specific extension
    for root, dirs, files in os.walk(network_path):
        for file in files:
            print((os.path.join(root, file)))     
            name = getfilename((os.path.join(root, file)))
            if name.lower() == filename.lower() and file.endswith(extension):
                found.append(os.path.join(root, file))
    if found:
        return found 
    return False