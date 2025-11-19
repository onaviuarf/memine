# Office 365 Domain Deployment Script

Script PowerShell per automatizzare il deployment di Microsoft Office 365 su computer in un dominio Windows Active Directory.

## Prerequisiti

- Windows PowerShell 5.1 o superiore
- Privilegi di amministratore locale
- Per deployment remoto:
  - Accesso di rete ai computer target
  - PowerShell Remoting abilitato sui target
  - Modulo Active Directory (per deployment su tutto il dominio)
- Connessione Internet per il download dei file di installazione

## File inclusi

- `Deploy-Office365.ps1` - Script principale di deployment
- `Office365-Config.xml` - File di configurazione XML per Office Deployment Tool

## Utilizzo

### Installazione locale

```powershell
# Installa Office 365 sul computer locale
.\Deploy-Office365.ps1 -Action Install
```

### Installazione su computer remoto

```powershell
# Installa su un singolo computer remoto
.\Deploy-Office365.ps1 -Action Install -ComputerName "PC001"

# Installa su più computer
.\Deploy-Office365.ps1 -Action Install -ComputerName "PC001", "PC002", "PC003"

# Con credenziali specifiche
$cred = Get-Credential
.\Deploy-Office365.ps1 -Action Install -ComputerName "PC001" -Credential $cred
```

### Installazione su tutti i computer del dominio

```powershell
# Tutti i computer del dominio
.\Deploy-Office365.ps1 -Action Install -AllDomainComputers

# Solo computer in una OU specifica
.\Deploy-Office365.ps1 -Action Install -AllDomainComputers -OUPath "OU=Workstations,DC=contoso,DC=com"
```

### Solo download dei file

```powershell
# Scarica i file di installazione senza installare
.\Deploy-Office365.ps1 -Action Download
```

### Disinstallazione

```powershell
# Disinstalla Office 365 dal computer locale
.\Deploy-Office365.ps1 -Action Uninstall
```

### Configurazione personalizzata

```powershell
# Usa un file di configurazione personalizzato
.\Deploy-Office365.ps1 -Action Install -ConfigFile "C:\Config\MyConfig.xml"
```

## Personalizzazione della configurazione

Il file `Office365-Config.xml` contiene la configurazione dell'installazione. Puoi modificarlo per:

- Cambiare la lingua di installazione
- Escludere applicazioni specifiche (Teams, OneDrive, ecc.)
- Aggiungere Visio o Project
- Modificare il canale di aggiornamento
- Personalizzare altre opzioni

### Canali di aggiornamento disponibili

- `Current` - Canale corrente (mensile)
- `MonthlyEnterprise` - Canale enterprise mensile
- `SemiAnnual` - Canale semestrale

### Esclusione applicazioni

Per escludere app, aggiungi righe nel file XML:

```xml
<ExcludeApp ID="Teams" />
<ExcludeApp ID="OneDrive" />
<ExcludeApp ID="Groove" />
<ExcludeApp ID="Lync" />
```

## Log

I log vengono salvati nella cartella `Logs` con formato `Office365_Deploy_YYYYMMDD.log`.

## Note importanti

1. **Larghezza di banda**: Il download iniziale di Office 365 è circa 2-4 GB
2. **Tempo di installazione**: L'installazione può richiedere 15-30 minuti per computer
3. **Chiusura applicazioni**: Le applicazioni Office verranno chiuse automaticamente durante l'installazione
4. **Versioni precedenti**: Le versioni MSI di Office verranno rimosse automaticamente

## Troubleshooting

### Errori comuni

- **Errore di connessione remota**: Verificare che PowerShell Remoting sia abilitato (`Enable-PSRemoting -Force`)
- **Errore di download**: Verificare la connessione Internet e le policy del firewall
- **Errore di permessi**: Eseguire PowerShell come amministratore

### Codici di errore ODT comuni

- `0` - Successo
- `17002` - Installazione non riuscita
- `17004` - Installazione annullata

## Documentazione Microsoft

- [Office Deployment Tool](https://docs.microsoft.com/it-it/deployoffice/overview-office-deployment-tool)
- [Opzioni di configurazione](https://docs.microsoft.com/it-it/deployoffice/office-deployment-tool-configuration-options)
