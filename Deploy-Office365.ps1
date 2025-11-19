<#
.SYNOPSIS
    Script per distribuire Microsoft Office 365 in un dominio Windows.

.DESCRIPTION
    Questo script automatizza il deployment di Office 365 su PC in un dominio Windows.
    Supporta installazione locale, remota su singoli PC o su tutti i PC del dominio.

.PARAMETER Action
    Azione da eseguire: Install, Uninstall, Download

.PARAMETER ComputerName
    Nome del computer target (opzionale, default: computer locale)

.PARAMETER AllDomainComputers
    Switch per distribuire su tutti i computer del dominio

.PARAMETER OUPath
    Path della OU specifica per filtrare i computer

.PARAMETER ConfigFile
    Path del file di configurazione XML (opzionale)

.PARAMETER LogPath
    Path per i file di log

.EXAMPLE
    .\Deploy-Office365.ps1 -Action Install
    Installa Office 365 sul computer locale

.EXAMPLE
    .\Deploy-Office365.ps1 -Action Install -ComputerName "PC001"
    Installa Office 365 sul computer remoto PC001

.EXAMPLE
    .\Deploy-Office365.ps1 -Action Install -AllDomainComputers
    Installa Office 365 su tutti i computer del dominio

.EXAMPLE
    .\Deploy-Office365.ps1 -Action Install -OUPath "OU=Workstations,DC=contoso,DC=com"
    Installa Office 365 su tutti i computer nella OU specificata

.NOTES
    Autore: IT Admin
    Versione: 1.0
    Richiede: PowerShell 5.1+, privilegi di amministratore
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet("Install", "Uninstall", "Download")]
    [string]$Action,

    [Parameter(Mandatory = $false)]
    [string[]]$ComputerName,

    [Parameter(Mandatory = $false)]
    [switch]$AllDomainComputers,

    [Parameter(Mandatory = $false)]
    [string]$OUPath,

    [Parameter(Mandatory = $false)]
    [string]$ConfigFile,

    [Parameter(Mandatory = $false)]
    [string]$LogPath = "$PSScriptRoot\Logs",

    [Parameter(Mandatory = $false)]
    [System.Management.Automation.PSCredential]$Credential
)

#region Configuration
$Script:ODTUrl = "https://download.microsoft.com/download/2/7/A/27AF1BE6-DD20-4CB4-B154-EBAB8A7D4A7E/officedeploymenttool_18129-20030.exe"
$Script:ODTPath = "$PSScriptRoot\ODT"
$Script:SetupExe = "$Script:ODTPath\setup.exe"
$Script:DefaultConfigFile = "$PSScriptRoot\Office365-Config.xml"
#endregion

#region Functions

function Write-Log {
    <#
    .SYNOPSIS
        Scrive messaggi nel file di log e nella console.
    #>
    param(
        [Parameter(Mandatory = $true)]
        [string]$Message,

        [Parameter(Mandatory = $false)]
        [ValidateSet("INFO", "WARNING", "ERROR", "SUCCESS")]
        [string]$Level = "INFO"
    )

    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logMessage = "[$timestamp] [$Level] $Message"

    # Crea directory log se non esiste
    if (-not (Test-Path $LogPath)) {
        New-Item -ItemType Directory -Path $LogPath -Force | Out-Null
    }

    $logFile = Join-Path $LogPath "Office365_Deploy_$(Get-Date -Format 'yyyyMMdd').log"
    Add-Content -Path $logFile -Value $logMessage

    switch ($Level) {
        "ERROR"   { Write-Host $logMessage -ForegroundColor Red }
        "WARNING" { Write-Host $logMessage -ForegroundColor Yellow }
        "SUCCESS" { Write-Host $logMessage -ForegroundColor Green }
        default   { Write-Host $logMessage }
    }
}

function Test-Administrator {
    <#
    .SYNOPSIS
        Verifica se lo script è in esecuzione con privilegi di amministratore.
    #>
    $currentUser = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($currentUser)
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

function Get-OfficeDeploymentTool {
    <#
    .SYNOPSIS
        Scarica e estrae l'Office Deployment Tool.
    #>
    Write-Log "Verifica Office Deployment Tool..." -Level INFO

    if (-not (Test-Path $Script:ODTPath)) {
        New-Item -ItemType Directory -Path $Script:ODTPath -Force | Out-Null
    }

    if (-not (Test-Path $Script:SetupExe)) {
        Write-Log "Download Office Deployment Tool in corso..." -Level INFO

        $odtInstaller = "$Script:ODTPath\ODTSetup.exe"

        try {
            # Scarica ODT
            $webClient = New-Object System.Net.WebClient
            $webClient.DownloadFile($Script:ODTUrl, $odtInstaller)

            # Estrai ODT
            Write-Log "Estrazione Office Deployment Tool..." -Level INFO
            Start-Process -FilePath $odtInstaller -ArgumentList "/quiet /extract:$Script:ODTPath" -Wait -NoNewWindow

            # Verifica estrazione
            if (Test-Path $Script:SetupExe) {
                Write-Log "Office Deployment Tool scaricato e estratto con successo." -Level SUCCESS
                Remove-Item $odtInstaller -Force -ErrorAction SilentlyContinue
            }
            else {
                throw "Setup.exe non trovato dopo l'estrazione"
            }
        }
        catch {
            Write-Log "Errore durante il download di ODT: $_" -Level ERROR
            return $false
        }
    }
    else {
        Write-Log "Office Deployment Tool gia presente." -Level INFO
    }

    return $true
}

function New-DefaultConfiguration {
    <#
    .SYNOPSIS
        Crea il file di configurazione XML predefinito per Office 365.
    #>
    $configContent = @"
<Configuration>
  <Add OfficeClientEdition="64" Channel="Current">
    <Product ID="O365ProPlusRetail">
      <Language ID="it-it" />
      <Language ID="en-us" />
      <ExcludeApp ID="Groove" />
      <ExcludeApp ID="Lync" />
    </Product>
  </Add>
  <Property Name="SharedComputerLicensing" Value="0" />
  <Property Name="PinIconsToTaskbar" Value="TRUE" />
  <Property Name="SCLCacheOverride" Value="0" />
  <Property Name="AUTOACTIVATE" Value="1" />
  <Property Name="FORCEAPPSHUTDOWN" Value="TRUE" />
  <Property Name="DeviceBasedLicensing" Value="0" />
  <Updates Enabled="TRUE" />
  <RemoveMSI />
  <AppSettings>
    <Setup Name="Company" Value="La Tua Azienda" />
  </AppSettings>
  <Display Level="None" AcceptEULA="TRUE" />
</Configuration>
"@

    try {
        $configContent | Out-File -FilePath $Script:DefaultConfigFile -Encoding UTF8 -Force
        Write-Log "File di configurazione creato: $Script:DefaultConfigFile" -Level SUCCESS
        return $true
    }
    catch {
        Write-Log "Errore nella creazione del file di configurazione: $_" -Level ERROR
        return $false
    }
}

function Get-DomainComputers {
    <#
    .SYNOPSIS
        Ottiene la lista dei computer dal dominio Active Directory.
    #>
    param(
        [string]$SearchBase
    )

    try {
        Import-Module ActiveDirectory -ErrorAction Stop

        $params = @{
            Filter = "OperatingSystem -like '*Windows*'"
            Properties = @("Name", "OperatingSystem", "Enabled")
        }

        if ($SearchBase) {
            $params.SearchBase = $SearchBase
        }

        $computers = Get-ADComputer @params | Where-Object { $_.Enabled -eq $true }

        Write-Log "Trovati $($computers.Count) computer nel dominio." -Level INFO
        return $computers.Name
    }
    catch {
        Write-Log "Errore nel recupero dei computer dal dominio: $_" -Level ERROR
        return @()
    }
}

function Test-ComputerConnection {
    <#
    .SYNOPSIS
        Verifica la connettività con un computer remoto.
    #>
    param(
        [string]$Computer
    )

    $result = Test-Connection -ComputerName $Computer -Count 1 -Quiet -ErrorAction SilentlyContinue
    return $result
}

function Install-Office365Local {
    <#
    .SYNOPSIS
        Installa Office 365 sul computer locale.
    #>
    param(
        [string]$ConfigurationFile
    )

    Write-Log "Avvio installazione Office 365 locale..." -Level INFO

    if (-not (Test-Path $Script:SetupExe)) {
        Write-Log "Setup.exe non trovato. Eseguire prima il download." -Level ERROR
        return $false
    }

    if (-not (Test-Path $ConfigurationFile)) {
        Write-Log "File di configurazione non trovato: $ConfigurationFile" -Level ERROR
        return $false
    }

    try {
        # Prima scarica i file di installazione
        Write-Log "Download dei file di installazione di Office..." -Level INFO
        $downloadProcess = Start-Process -FilePath $Script:SetupExe -ArgumentList "/download `"$ConfigurationFile`"" -Wait -PassThru -NoNewWindow

        if ($downloadProcess.ExitCode -ne 0) {
            Write-Log "Errore durante il download dei file di Office. Exit code: $($downloadProcess.ExitCode)" -Level ERROR
            return $false
        }

        # Poi installa
        Write-Log "Installazione di Office 365 in corso..." -Level INFO
        $installProcess = Start-Process -FilePath $Script:SetupExe -ArgumentList "/configure `"$ConfigurationFile`"" -Wait -PassThru -NoNewWindow

        if ($installProcess.ExitCode -eq 0) {
            Write-Log "Office 365 installato con successo!" -Level SUCCESS
            return $true
        }
        else {
            Write-Log "Errore durante l'installazione. Exit code: $($installProcess.ExitCode)" -Level ERROR
            return $false
        }
    }
    catch {
        Write-Log "Errore durante l'installazione: $_" -Level ERROR
        return $false
    }
}

function Install-Office365Remote {
    <#
    .SYNOPSIS
        Installa Office 365 su un computer remoto.
    #>
    param(
        [string]$Computer,
        [string]$ConfigurationFile,
        [System.Management.Automation.PSCredential]$RemoteCredential
    )

    Write-Log "Avvio installazione Office 365 su $Computer..." -Level INFO

    # Verifica connettività
    if (-not (Test-ComputerConnection -Computer $Computer)) {
        Write-Log "Computer $Computer non raggiungibile." -Level ERROR
        return $false
    }

    try {
        # Copia i file necessari sul computer remoto
        $remotePath = "\\$Computer\C$\Temp\Office365Deploy"

        if (-not (Test-Path $remotePath)) {
            New-Item -ItemType Directory -Path $remotePath -Force | Out-Null
        }

        # Copia setup.exe e configurazione
        Copy-Item -Path $Script:SetupExe -Destination $remotePath -Force
        Copy-Item -Path $ConfigurationFile -Destination $remotePath -Force

        # Copia anche i file di Office se esistono
        $officeDataPath = "$Script:ODTPath\Office"
        if (Test-Path $officeDataPath) {
            Write-Log "Copia dei file di installazione di Office su $Computer..." -Level INFO
            Copy-Item -Path $officeDataPath -Destination $remotePath -Recurse -Force
        }

        # Esegui installazione remota
        $remoteConfigFile = "C:\Temp\Office365Deploy\$(Split-Path $ConfigurationFile -Leaf)"
        $remoteSetupExe = "C:\Temp\Office365Deploy\setup.exe"

        $scriptBlock = {
            param($SetupPath, $ConfigPath)

            # Download dei file
            $downloadResult = Start-Process -FilePath $SetupPath -ArgumentList "/download `"$ConfigPath`"" -Wait -PassThru -NoNewWindow
            if ($downloadResult.ExitCode -ne 0) {
                return @{
                    Success = $false
                    Message = "Download fallito. Exit code: $($downloadResult.ExitCode)"
                }
            }

            # Installazione
            $installResult = Start-Process -FilePath $SetupPath -ArgumentList "/configure `"$ConfigPath`"" -Wait -PassThru -NoNewWindow

            return @{
                Success = ($installResult.ExitCode -eq 0)
                ExitCode = $installResult.ExitCode
                Message = if ($installResult.ExitCode -eq 0) { "Installazione completata" } else { "Errore installazione" }
            }
        }

        $invokeParams = @{
            ComputerName = $Computer
            ScriptBlock = $scriptBlock
            ArgumentList = @($remoteSetupExe, $remoteConfigFile)
        }

        if ($RemoteCredential) {
            $invokeParams.Credential = $RemoteCredential
        }

        $result = Invoke-Command @invokeParams

        if ($result.Success) {
            Write-Log "Office 365 installato con successo su $Computer!" -Level SUCCESS
            return $true
        }
        else {
            Write-Log "Errore durante l'installazione su $Computer : $($result.Message)" -Level ERROR
            return $false
        }
    }
    catch {
        Write-Log "Errore durante l'installazione remota su $Computer : $_" -Level ERROR
        return $false
    }
}

function Uninstall-Office365 {
    <#
    .SYNOPSIS
        Disinstalla Office 365.
    #>
    param(
        [string]$Computer = $env:COMPUTERNAME
    )

    Write-Log "Avvio disinstallazione Office 365 su $Computer..." -Level INFO

    # Crea configurazione per la rimozione
    $uninstallConfig = @"
<Configuration>
  <Remove All="TRUE" />
  <Display Level="None" AcceptEULA="TRUE" />
</Configuration>
"@

    $uninstallConfigPath = "$Script:ODTPath\Uninstall-Config.xml"
    $uninstallConfig | Out-File -FilePath $uninstallConfigPath -Encoding UTF8 -Force

    if ($Computer -eq $env:COMPUTERNAME) {
        # Disinstallazione locale
        try {
            $process = Start-Process -FilePath $Script:SetupExe -ArgumentList "/configure `"$uninstallConfigPath`"" -Wait -PassThru -NoNewWindow

            if ($process.ExitCode -eq 0) {
                Write-Log "Office 365 disinstallato con successo!" -Level SUCCESS
                return $true
            }
            else {
                Write-Log "Errore durante la disinstallazione. Exit code: $($process.ExitCode)" -Level ERROR
                return $false
            }
        }
        catch {
            Write-Log "Errore durante la disinstallazione: $_" -Level ERROR
            return $false
        }
    }
    else {
        # Disinstallazione remota
        # Implementazione simile a Install-Office365Remote
        Write-Log "Disinstallazione remota non ancora implementata." -Level WARNING
        return $false
    }
}

function Show-Summary {
    <#
    .SYNOPSIS
        Mostra il riepilogo delle operazioni.
    #>
    param(
        [hashtable]$Results
    )

    Write-Host "`n========== RIEPILOGO DEPLOYMENT ==========" -ForegroundColor Cyan
    Write-Host "Totale computer: $($Results.Total)" -ForegroundColor White
    Write-Host "Successi: $($Results.Success)" -ForegroundColor Green
    Write-Host "Fallimenti: $($Results.Failed)" -ForegroundColor Red
    Write-Host "Saltati: $($Results.Skipped)" -ForegroundColor Yellow
    Write-Host "==========================================`n" -ForegroundColor Cyan

    if ($Results.FailedComputers.Count -gt 0) {
        Write-Host "Computer con errori:" -ForegroundColor Red
        $Results.FailedComputers | ForEach-Object { Write-Host "  - $_" -ForegroundColor Red }
    }
}

#endregion

#region Main Script

# Verifica privilegi di amministratore
if (-not (Test-Administrator)) {
    Write-Log "Questo script richiede privilegi di amministratore." -Level ERROR
    exit 1
}

Write-Log "=== Avvio script di deployment Office 365 ===" -Level INFO
Write-Log "Azione: $Action" -Level INFO

# Determina il file di configurazione
if ($ConfigFile -and (Test-Path $ConfigFile)) {
    $activeConfig = $ConfigFile
}
else {
    if (-not (Test-Path $Script:DefaultConfigFile)) {
        Write-Log "Creazione file di configurazione predefinito..." -Level INFO
        if (-not (New-DefaultConfiguration)) {
            Write-Log "Impossibile creare il file di configurazione." -Level ERROR
            exit 1
        }
    }
    $activeConfig = $Script:DefaultConfigFile
}

Write-Log "File di configurazione: $activeConfig" -Level INFO

# Scarica ODT se necessario
if (-not (Get-OfficeDeploymentTool)) {
    Write-Log "Impossibile ottenere Office Deployment Tool." -Level ERROR
    exit 1
}

# Determina i computer target
$targetComputers = @()

if ($AllDomainComputers) {
    $targetComputers = Get-DomainComputers -SearchBase $OUPath
}
elseif ($ComputerName) {
    $targetComputers = $ComputerName
}
else {
    $targetComputers = @($env:COMPUTERNAME)
}

if ($targetComputers.Count -eq 0) {
    Write-Log "Nessun computer target specificato." -Level ERROR
    exit 1
}

Write-Log "Computer target: $($targetComputers.Count)" -Level INFO

# Esegui azione
$results = @{
    Total = $targetComputers.Count
    Success = 0
    Failed = 0
    Skipped = 0
    FailedComputers = @()
}

switch ($Action) {
    "Download" {
        Write-Log "Download dei file di installazione di Office..." -Level INFO
        $downloadProcess = Start-Process -FilePath $Script:SetupExe -ArgumentList "/download `"$activeConfig`"" -Wait -PassThru -NoNewWindow

        if ($downloadProcess.ExitCode -eq 0) {
            Write-Log "Download completato con successo!" -Level SUCCESS
        }
        else {
            Write-Log "Errore durante il download. Exit code: $($downloadProcess.ExitCode)" -Level ERROR
        }
    }

    "Install" {
        foreach ($computer in $targetComputers) {
            Write-Log "Elaborazione: $computer" -Level INFO

            $success = $false

            if ($computer -eq $env:COMPUTERNAME) {
                $success = Install-Office365Local -ConfigurationFile $activeConfig
            }
            else {
                $success = Install-Office365Remote -Computer $computer -ConfigurationFile $activeConfig -RemoteCredential $Credential
            }

            if ($success) {
                $results.Success++
            }
            else {
                $results.Failed++
                $results.FailedComputers += $computer
            }
        }
    }

    "Uninstall" {
        foreach ($computer in $targetComputers) {
            Write-Log "Elaborazione: $computer" -Level INFO

            $success = Uninstall-Office365 -Computer $computer

            if ($success) {
                $results.Success++
            }
            else {
                $results.Failed++
                $results.FailedComputers += $computer
            }
        }
    }
}

# Mostra riepilogo
if ($Action -ne "Download") {
    Show-Summary -Results $results
}

Write-Log "=== Script completato ===" -Level INFO

#endregion
