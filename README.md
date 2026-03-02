# Rock Paper Scissors (Python)

Projeto de Pedra, Papel e Tesoura com foco em portfólio:

- lógica separada e reutilizável;
- funções testáveis;
- testes automatizados;
- CI no GitHub Actions.

## Requisitos

- Python 3.10+

## Como executar

```bash
python rps.py
```

## Como rodar os testes

```bash
python -m unittest discover -s tests -v
```

## Estrutura

- `rps.py`: jogo CLI + regras e utilitários testáveis
- `tests/test_rps.py`: suíte de testes unitários
- `.github/workflows/ci.yml`: pipeline de testes no GitHub
- `Rock Paper Scissors.ipynb`: notebook original

## Melhorias já aplicadas

- validação robusta da entrada (`R`, `P`, `S`)
- regra de vencedor centralizada
- resultado de rodada estruturado com `RoundResult`
- mensagens formatadas por função dedicada
- `ask_play_again` com injeção de I/O para facilitar testes
