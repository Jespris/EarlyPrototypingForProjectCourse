import winreg
from win32com.shell import shell, shellcon
# pywin32 docs: https://mhammond.github.io/pywin32


def registry_keys():
    hkey_machine_parent = winreg.ConnectRegistry(None, winreg.HKEY_LOCAL_MACHINE)  # parent to entries about local machine
    # print(hkey_machine_parent.handle.real)
    hkey_user_parent = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)  # parent to entries about user


def system_paths():
    # expand common strings
    # recognized environment variables:
    # https://learn.microsoft.com/en-us/windows/deployment/usmt/usmt-recognized-environment-variables

    print(winreg.ExpandEnvironmentStrings("%windir%"))
    print(winreg.ExpandEnvironmentStrings("%COMMONPROGRAMFILES%"))
    print(winreg.ExpandEnvironmentStrings("%PROGRAMFILES%"))
    print(winreg.ExpandEnvironmentStrings("%ALLUSERSPROFILE%"))


def win_shell():
    program_files_path = shell.SHGetKnownFolderPath(shellcon.FOLDERID_ProgramFiles, 0)
    print(program_files_path)



def main():
    #registry_keys()
    #system_paths()
    win_shell()


if __name__ == "__main__":
    main()


