import std.stdio;
import core.sys.windows.windows;
import core.sys.windows.process;
import core.sys.windows.memory;
import core.sys.windows.kernel32;

void main(string[] args) {
    if (args.length < 3) {
        writeln("Uso: dlang_injector <PID> <caminho da DLL>");
        return;
    }

    int pid = to!int(args[1]);
    string dllPath = args[2];

    HANDLE hProcess = OpenProcess(PROCESS_ALL_ACCESS, false, pid);
    if (hProcess == null) {
        writeln("Erro ao abrir o processo: ", GetLastError());
        return;
    }

    void* pRemoteMemory = VirtualAllocEx(hProcess, null, dllPath.length, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    if (pRemoteMemory == null) {
        writeln("Erro ao alocar memória: ", GetLastError());
        CloseHandle(hProcess);
        return;
    }

    if (WriteProcessMemory(hProcess, pRemoteMemory, cast(void*)dllPath.ptr, dllPath.length, null) == 0) {
        writeln("Erro ao escrever na memória: ", GetLastError());
        VirtualFreeEx(hProcess, pRemoteMemory, 0, MEM_RELEASE);
        CloseHandle(hProcess);
        return;
    }

    HANDLE hThread = CreateRemoteThread(hProcess, null, 0, cast(LPTHREAD_START_ROUTINE)GetProcAddress(GetModuleHandleA("kernel32.dll"), "LoadLibraryA"), pRemoteMemory, 0, null);
    if (hThread == null) {
        writeln("Erro ao criar thread: ", GetLastError());
        VirtualFreeEx(hProcess, pRemoteMemory, 0, MEM_RELEASE);
        CloseHandle(hProcess);
        return;
    }

    WaitForSingleObject(hThread, INFINITE);
    CloseHandle(hThread);
    VirtualFreeEx(hProcess, pRemoteMemory, 0, MEM_RELEASE);
    CloseHandle(hProcess);

    writeln("DLL injetada");
}
