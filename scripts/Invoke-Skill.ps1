<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-pdpd-breach-72h-response.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-pdpd-breach-72h-response'
)

$ErrorActionPreference = 'Stop'
$SkillId = '086'
$SkillSlug = 'dgt-pdpd-breach-72h-response'
$RepoUrl = 'https://github.com/vbc-official/dgt-pdpd-breach-72h-response.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin sự cố ban đầu'; Detail = 'Thời điểm phát hiện, hệ thống bị ảnh hưởng, vectơ tấn công hoặc nguyên nhân rò rỉ.' },
    @{ Field = 'Phạm vi dữ liệu bị lộ'; Detail = 'Số lượng bản ghi ước tính, loại dữ liệu (tên, SĐT, email, CCCD, thẻ thanh toán, mật khẩu, dữ liệu nhạy cảm).' },
    @{ Field = 'Đội phản ứng nhanh (IRT)'; Detail = 'Danh sách liên hệ khẩn cấp gồm DPO, CTO/IT Security, Pháp chế, Truyền thông và Lãnh đạo.' },
    @{ Field = 'Log kỹ thuật & bằng chứng'; Detail = 'Nhật ký truy cập, địa chỉ IP bất thường, ảnh chụp bằng chứng cần bảo toàn cho điều tra.' }
)
$Checklist = @(
    'Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân (Data Breach Playbook) kèm sơ đồ phân công 72 giờ.',
    'Mẫu Thông báo sự cố vi phạm dữ liệu cá nhân gửi Cục A05 (bản sơ bộ và bản đầy đủ).',
    'Mẫu thông báo cảnh báo và hướng dẫn an toàn gửi tới khách hàng/nhân sự bị ảnh hưởng.',
    'Biên bản đánh giá nguyên nhân gốc rễ (RCA) và nhật ký khắc phục hậu sự cố.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
