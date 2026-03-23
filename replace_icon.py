import ctypes
import ctypes.wintypes as wintypes
import struct
import os

# Windows API Constants
RT_ICON = 3
RT_GROUP_ICON = 14

kernel32 = ctypes.windll.kernel32
UpdateResource = kernel32.UpdateResourceW
UpdateResource.argtypes = [wintypes.HANDLE, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.WORD, wintypes.LPVOID, wintypes.DWORD]
UpdateResource.restype = wintypes.BOOL

def MAKEINTRESOURCEW(i):
    return ctypes.cast(ctypes.c_void_p(i), wintypes.LPCWSTR)

def replace_icon(exe_path, ico_path):
    exe_path = os.path.abspath(exe_path)
    ico_path = os.path.abspath(ico_path)
    print(f"Replacing icon in {exe_path} with {ico_path}...")
    
    with open(ico_path, 'rb') as f:
        ico_data = f.read()
    
    idReserved, idType, idCount = struct.unpack('<HHH', ico_data[:6])
    if idReserved != 0 or idType != 1:
        print("Invalid ICO file.")
        return False
    
    print(f"ICO contains {idCount} icons.")
    
    handle = kernel32.BeginUpdateResourceW(exe_path, False)
    if not handle:
        print(f"Could not begin update. Error: {kernel32.GetLastError()}")
        return False
    
    rt_icon = MAKEINTRESOURCEW(RT_ICON)
    rt_group_icon = MAKEINTRESOURCEW(RT_GROUP_ICON)
    
    try:
        group_icon_data = ico_data[:6]
        
        for i in range(idCount):
            idx = 6 + i * 16
            header_bytes = ico_data[idx:idx+16]
            # Width, Height, Colors, Reserved, Planes, Bpp, Size, Offset
            bWidth, bHeight, bColorCount, bReserved, wPlanes, wBitCount, dwBytesInRes, dwImageOffset = struct.unpack('<BBBBHHII', header_bytes)
            
            icon_image_data = ico_data[dwImageOffset : dwImageOffset + dwBytesInRes]
            icon_id = i + 101 # Use 101, 102, ...
            res_name = MAKEINTRESOURCEW(icon_id)
            
            print(f"  Updating RT_ICON {icon_id} (Size: {dwBytesInRes})")
            if not UpdateResource(handle, rt_icon, res_name, 0, icon_image_data, dwBytesInRes):
                print(f"    Failed. Error: {kernel32.GetLastError()}")
                raise Exception("UpdateResourceW failed")
            
            # GRPICONDIRENTRY: 14 bytes
            group_icon_data += struct.pack('<BBBBHH I H', bWidth, bHeight, bColorCount, bReserved, wPlanes, wBitCount, dwBytesInRes, icon_id)
        
        # Write RT_GROUP_ICON to standard IDs
        for gid in [1, 128]:
            res_name = MAKEINTRESOURCEW(gid)
            if UpdateResource(handle, rt_group_icon, res_name, 0, group_icon_data, len(group_icon_data)):
                print(f"  Set RT_GROUP_ICON {gid}")
            else:
                print(f"  Failed RT_GROUP_ICON {gid}. Error: {kernel32.GetLastError()}")
                
    except Exception as e:
        print(f"Error: {e}")
        kernel32.EndUpdateResourceW(handle, True)
        return False
    
    print("Committing changes...")
    if kernel32.EndUpdateResourceW(handle, False):
        print("Success.")
        return True
    else:
        print(f"Final commit failed. Error: {kernel32.GetLastError()}")
        return False

if __name__ == "__main__":
    replace_icon("Setup.exe", "icon.ico")
