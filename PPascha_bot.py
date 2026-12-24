Program: Starting Squirrel Updater: --install .
Program: Starting install, writing to C:\Users\hp\AppData\Local\SquirrelTemp
Program: About to install to: C:\Users\hp\AppData\Local\Discord
SingleGlobalInstance: Grabbing lockfile with timeout of 00:00:10
CheckForUpdateImpl: Reading RELEASES file from C:\Users\hp\AppData\Local\SquirrelTemp
CheckForUpdateImpl: Remote version 1.0.9059 differs from local 
CheckForUpdateImpl: First run or local directory is corrupt, starting from scratc
ApplyReleasesImpl: Writing files to app directory: C:\Users\hp\AppData\Local\Discord\app-1.0.9059
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\app.ico to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\app.ico
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\chrome_100_percent.pak to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\chrome_100_percent.pak
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\chrome_200_percent.pak to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\chrome_200_percent.pak
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\d3dcompiler_47.dll to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\d3dcompiler_47.dll
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\Discord.exe to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\Discord.exe
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\Discord.exe.sig to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\Discord.exe.sig
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\ffmpeg.dll to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\ffmpeg.dll
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\installer.db to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\installer.db
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\icudtl.dat to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\icudtl.dat
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\libEGL.dll to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\libEGL.dll
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\libGLESv2.dll to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\libGLESv2.dll
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\snapshot_blob.bin to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\snapshot_blob.bin
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\resources.pak to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\resources.pak
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\updater.node to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\updater.node
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\v8_context_snapshot.bin to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\v8_context_snapshot.bin
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app-1.0.9059\lib\net45\vk_swiftshader_icd.json to C:\Users\hp\AppData\Local\Discord\app-1.0.9059\vk_swiftshader_icd.json
ApplyReleasesImpl: Moving file C:\Users\hp\AppData\Local\Discord\app IEnableLogger: Failed to remove existing directory on full install, is the app still running???: System.IO.IOException: L'accès au chemin d'accès 'C:\Users\hp\AppData\Local\Discord' est refusé.
   à System.IO.Directory.InternalMove(String sourceDirName, String destDirName, Boolean checkHost)
   à Squirrel.Utility.<DeleteDirectory>d__22.MoveNext()
--- Fin de la trace de la pile à partir de l'emplacement précédent au niveau duquel l'exception a été levée ---
   à System.Runtime.CompilerServices.TaskAwaiter.ThrowForNonSuccess(Task task)
   à System.Runtime.CompilerServices.TaskAwaiter.HandleNonSuccessAndDebuggerNotification(Task task)
   à Squirrel.Utility.<LogIfThrows>d__37.MoveNext()
10504> 2026-12-24 15:01:17> Unhandled exception: System.AggregateException: Une ou plusieurs erreurs se sont produites. ---> System.IO.IOException: L'accès au chemin d'accès 'C:\Users\hp\AppData\Local\Discord' est refusé.
   à System.IO.Directory.InternalMove(String sourceDirName, String destDirName, Boolean checkHost)
   à Squirrel.Utility.<DeleteDirectory>d__22.MoveNext()
--- Fin de la trace de la pile à partir de l'emplacement précédent au niveau duquel l'exception a été levée ---
   à System.Runtime.CompilerServices.TaskAwaiter.ThrowForNonSuccess(Task task)
   à System.Runtime.CompilerServices.TaskAwaiter.HandleNonSuccessAndDebuggerNotification(Task task)
   à Squirrel.Utility.<LogIfThrows>d__37.MoveNext()
--- Fin de la trace de la pile à partir de l'emplacement précédent au niveau duquel l'exception a été levée ---
   à System.Runtime.CompilerServices.TaskAwaiter.ThrowForNonSuccess(Task task)
   à System.Runtime.CompilerServices.TaskAwaiter.HandleNonSuccessAndDebuggerNotification(Task task)
   à Squirrel.Update.Program.<Install>d__5.MoveNext()
   --- Fin de la trace de la pile d'exception interne ---
   à System.Threading.Tasks.Task.ThrowIfExceptional(Boolean includeTaskCanceledExceptions)
   à System.Threading.Tasks.Task.Wait(Int32 millisecondsTimeout, CancellationToken cancellationToken)
   à System.Threading.Tasks.Task.Wait()
   à Squirrel.Update.Program.executeCommandLine(String[] args)
   à Squirrel.Update.Program.main(String[] args)
---> (Exception interne #0) System.IO.IOException: L'accès au chemin d'accès 'C:\Users\hp\AppData\Local\Discord' est refusé.
   à System.IO.Directory.InternalMove(String sourceDirName, String destDirName, Boolean checkHost)
   à Squirrel.Utility.<DeleteDirectory>d__22.MoveNext()
--- Fin de la trace de la pile à partir de l'emplacement précédent au niveau duquel l'exception a été levée ---
   à System.Runtime.CompilerServices.TaskAwaiter.ThrowForNonSuccess(Task task)
   à System.Runtime.CompilerServices.TaskAwaiter.HandleNonSuccessAndDebuggerNotification(Task task)
   à Squirrel.Utility.<LogIfThrows>d__37.MoveNext()
--- Fin de la trace de la pile à partir de l'emplacement précédent au niveau duquel l'exception a été levée ---
   à System.Runtime.CompilerServices.TaskAwaiter.ThrowForNonSuccess(Task task)
   à System.Runtime.CompilerServices.TaskAwaiter.HandleNonSuccessAndDebuggerNotification(Task task)
   à Squirrel.Update.Program.<Install>d__5.MoveNext()<---

