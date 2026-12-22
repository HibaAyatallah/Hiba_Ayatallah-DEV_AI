function Send-Json {
    param([string]$Url, [hashtable]$Corps)
    Invoke-RestMethod -Uri $Url -Method Post -ContentType 'application/json' `
        -Body ([Text.Encoding]::UTF8.GetBytes(($Corps | ConvertTo-Json))) -TimeoutSec 300
}

function Get-RagStats {
    Invoke-RestMethod -Uri 'http://localhost:8000/v1/rag/stats' -TimeoutSec 10
}

function Ask-Rag {
    param([string]$Question, [string]$Tp)
    $corps = @{ question = $Question }
    if ($Tp) { $corps.tp = $Tp }
    Send-Json -Url 'http://localhost:8000/v1/rag/ask' -Corps $corps
}

function Test-Ollama {
    Invoke-RestMethod -Uri 'http://localhost:11434/api/tags' -TimeoutSec 3
}

function Ask-Llm {
    param([string]$Question)
    Send-Json -Url 'http://localhost:11434/api/generate' -Corps @{
        model = 'qwen2.5:3b'; prompt = $Question; stream = $false
    }
}
