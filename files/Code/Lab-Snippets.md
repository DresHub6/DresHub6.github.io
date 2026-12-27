# Andre’s home labs

These are short command and configuration examples from the seven reports. The commands refer to the original lab environments. The runnable part of this package is [local_checks.py](local_checks.py), which reads the four CSVs in the **Offline checks** folder using the Python standard library.

## IT asset inventory

```powershell
.\Get-AssetInventory.ps1 -OutFile .\inventory.csv
```

I checked the output against LAB-LINUX01 in Snipe-IT. A fresh CSV upload picked up the specs automatically once I used `Asset Notes` as the column header.

## Segmented home network

```sh
./test_matrix.sh
./test_ports.sh
```

The ping matrix and the TCP checks tested different things. The false pass showed up when I put a listener on TCP 80 on the guest phone. In the forward chain in `fw.nft`, the guest drop had to come before the broader Trusted rule.

```nft
iifname $TRUSTED oifname $GUEST log prefix "FW-TO-GUEST " counter drop
iifname $TRUSTED accept
```

## TicketDesk QA

```sh
python -m pytest tests -v --tb=no
python -m pytest tests -k tc24 -vv --tb=line
```

TC24 covered the two searches that slipped through the original tests. A literal `%` or `_` in the search box could act like a SQL wildcard.

## Security monitoring and alert triage

```sh
python3 wazuh_triage.py sample_alerts.json --min-level 5
```

I used a 29-record sample in Wazuh’s JSON format. One correlation alert grouped the 24 failed SSH logins, so I counted 24 attempts.

## Active Directory and user support

```powershell
Get-ADPrincipalGroupMembership ohaddad | Select-Object Name
```

This is the group lookup I’d use on the domain. In the local model, removing Omar from SG-Finance changed his Finance access to Deny. Restoring his membership brought all 52 checks back to baseline.

## Windows 11 imaging and deployment

The design uses `deploy.cmd` in WinPE. I kept the `WIPE` confirmation ahead of disk changes. The naming setting in `unattend.xml` leaves Windows to generate a name for each target.

```xml
<!-- unattend.xml -->  <ComputerName>*</ComputerName>
```

The CSV covers the five VM combinations I used to check host capacity. The two restores still need a Hyper-V test.

## Azure VM and cost controls

```python
forecast_hit = forecast_cents >= budget_cents  # Local Python model
```

At $2.50 in sample spending, changing the forecast from $4.99 to $5.00 triggered the forecast condition. The separate policy model checked VM size, region and the owner tag on seven sample requests.
