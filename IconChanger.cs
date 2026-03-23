using System;
using System.IO;
using System.Runtime.InteropServices;

public class IconChanger
{
    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern IntPtr BeginUpdateResource(string pFileName, bool bDeleteExistingResources);

    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool UpdateResource(IntPtr hUpdate, IntPtr lpType, IntPtr lpName, ushort wLanguage, byte[] lpData, uint cbData);

    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool EndUpdateResource(IntPtr hUpdate, bool fDiscard);

    public static void ReplaceIcon(string exePath, string icoPath)
    {
        byte[] icoData = File.ReadAllBytes(icoPath);
        ushort count = BitConverter.ToUInt16(icoData, 4);
        
        IntPtr hUpdate = BeginUpdateResource(exePath, false);
        if (hUpdate == IntPtr.Zero) throw new Exception("BeginUpdateResource failed: " + Marshal.GetLastWin32Error());

        try
        {
            byte[] groupData = new byte[6 + count * 14];
            Array.Copy(icoData, 0, groupData, 0, 6);
            
            for (int i = 0; i < count; i++)
            {
                int icoEntryOffset = 6 + i * 16;
                int iconSize = BitConverter.ToInt32(icoData, icoEntryOffset + 8);
                int iconOffset = BitConverter.ToInt32(icoData, icoEntryOffset + 12);
                
                byte[] iconData = new byte[iconSize];
                Array.Copy(icoData, iconOffset, iconData, 0, iconSize);
                
                ushort iconId = (ushort)(i + 101);
                
                // RT_ICON = 3
                if (!UpdateResource(hUpdate, (IntPtr)3, (IntPtr)iconId, 0, iconData, (uint)iconSize))
                    throw new Exception("UpdateResource(RT_ICON) failed: " + Marshal.GetLastWin32Error());
                
                // Copy header (width, height, colors, reserved, planes, bpp, size)
                Array.Copy(icoData, icoEntryOffset, groupData, 6 + i * 14, 12);
                // Set ID
                byte[] idBytes = BitConverter.GetBytes(iconId);
                Array.Copy(idBytes, 0, groupData, 6 + i * 14 + 12, 2);
            }
            
            // RT_GROUP_ICON = 14, ID = 1
            if (!UpdateResource(hUpdate, (IntPtr)14, (IntPtr)1, 0, groupData, (uint)groupData.Length))
                throw new Exception("UpdateResource(RT_GROUP_ICON) failed: " + Marshal.GetLastWin32Error());
            
            // Try ID 128 too
            UpdateResource(hUpdate, (IntPtr)14, (IntPtr)128, 0, groupData, (uint)groupData.Length);
        }
        catch (Exception ex)
        {
            EndUpdateResource(hUpdate, true);
            throw ex;
        }

        if (!EndUpdateResource(hUpdate, false)) throw new Exception("EndUpdateResource failed: " + Marshal.GetLastWin32Error());
        Console.WriteLine("Icon replaced successfully.");
    }
}
