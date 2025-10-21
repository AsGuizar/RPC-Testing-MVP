@echo off
REM Build and Compile Script for RPC Testing MVP (Windows)
REM This script compiles all the protocol-specific modules

echo ========================================
echo Building RPC Testing MVP Components...
echo ========================================
echo.

REM ============================================
REM 1. Build gRPC Module
REM ============================================
echo [1/3] Building gRPC Module...

cd 01-grpc-module

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.7+
    exit /b 1
)

REM Install required Python packages
echo   Installing Python dependencies...
python -m pip install --quiet grpcio grpcio-tools

REM Generate Python code from proto files
echo   Generating gRPC code from proto files...
cd proto
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. testing_service.proto
cd ..

echo   SUCCESS: gRPC module built successfully
echo.

cd ..

REM ============================================
REM 2. Build RMI Module
REM ============================================
echo [2/3] Building RMI Module...

cd 02-rmi-module

REM Check if Java is available
javac -version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Java compiler (javac) not found. Please install JDK 8+
    exit /b 1
)

REM Create build directory
if not exist build mkdir build
if not exist lib mkdir lib

REM Download JSON library for Java (if not present)
if not exist "lib\json.jar" (
    echo   Downloading JSON library for Java...
    curl -L -o lib\json.jar https://repo1.maven.org/maven2/org/json/json/20210307/json-20210307.jar
)

REM Compile Java source files with UTF-8 encoding
echo   Compiling Java RMI classes...
javac -encoding UTF-8 -d build -cp lib\json.jar src\*.java

if errorlevel 1 (
    echo ERROR: Java compilation failed
    exit /b 1
)

echo   SUCCESS: RMI module built successfully
echo.

cd ..

REM ============================================
REM 3. Build .NET Remoting Module
REM ============================================
echo [3/3] Building .NET Remoting Module...

cd 03-netremoting-module

REM Check if C# compiler is available
where csc >nul 2>&1
if errorlevel 1 (
    echo WARNING: C# compiler (csc) not found.
    echo Please install .NET Framework SDK or Visual Studio
    echo Skipping .NET Remoting module...
    goto skip_dotnet
)

REM Create bin directory
if not exist bin mkdir bin
if not exist lib mkdir lib

REM Check if Newtonsoft.Json.dll is available
if not exist "lib\Newtonsoft.Json.dll" (
    echo   WARNING: Newtonsoft.Json.dll not found in lib\
    echo   Please download it from: https://www.nuget.org/packages/Newtonsoft.Json/
    echo   Or install via NuGet: Install-Package Newtonsoft.Json
    echo   Compiling without JSON support...
)

REM Compile Server
echo   Compiling .NET Remoting Server...
csc /out:bin\NetRemotingServer.exe /target:exe src\RemoteObject.cs src\ServerHost.cs

REM Compile Client
echo   Compiling .NET Remoting Client...
if exist "lib\Newtonsoft.Json.dll" (
    csc /out:bin\NetRemotingClient.exe /target:exe /reference:lib\Newtonsoft.Json.dll src\RemoteObject.cs src\NetRemotingClient.cs
) else (
    echo   Skipping client compilation (Newtonsoft.Json.dll missing)
)

echo   SUCCESS: .NET Remoting module built successfully
echo.

:skip_dotnet
cd ..

REM ============================================
REM Setup CLI Tool
REM ============================================
echo Setting up CLI tool...

cd cli-tool

REM Create util directory if it doesn't exist
if not exist util mkdir util

REM Create __init__.py for util package
type nul > util\__init__.py

echo   SUCCESS: CLI tool setup complete
echo.

cd ..

REM ============================================
REM Summary
REM ============================================
echo.
echo ========================================
echo Build completed successfully!
echo ========================================
echo.
echo To start testing:
echo   1. Start the servers:
echo      - gRPC:    python 01-grpc-module\grpc_server.py
echo      - RMI:     java -cp 02-rmi-module\build;02-rmi-module\lib\json.jar RemoteImpl
echo      - .NET:    03-netremoting-module\bin\NetRemotingServer.exe
echo.
echo   2. Run the CLI:
echo      cd cli-tool
echo      python main.py --protocol grpc --method SayHello --params World
echo.
pause