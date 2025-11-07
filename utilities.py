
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
