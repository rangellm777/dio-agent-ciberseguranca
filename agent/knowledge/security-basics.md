# Fundamentos de Segurança da Informação

Material de referência consultado pelo agente durante análises defensivas de código, configuração e infraestrutura.

## Conceitos centrais
- **Vulnerabilidade:** fraqueza em código, configuração, processo ou arquitetura que pode ser explorada. Exemplo: consulta SQL montada por concatenação de texto vindo do usuário.
- **Ameaça:** evento, ator ou condição com potencial de causar dano explorando uma vulnerabilidade. Exemplo: tentativa automatizada de contornar autenticação em uma aplicação web exposta.
- **Risco:** probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ao ativo ou ao negócio.

## Tríade CIA
1. **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem a informação. Quebra típica: vazamento de credenciais ou leitura indevida de banco de dados.
2. **Integridade:** garantir que dados e sistemas não sejam alterados sem autorização. Quebra típica: modificação de registros, escalação de privilégio ou adulteração de transações.
3. **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessários. Quebra típica: negação de serviço, corrupção de banco ou queda por má configuração.

## Matriz de severidade (referência)
- **Crítica:** Alto impacto e Alta probabilidade.
- **Alta:** Alto impacto e Média probabilidade, ou Médio impacto e Alta probabilidade.
- **Média:** Alto impacto e Baixa probabilidade, Médio impacto e Média probabilidade, ou Baixo impacto e Alta probabilidade.
- **Baixa:** Médio impacto e Baixa probabilidade, ou Baixo impacto e Baixa/Média probabilidade.

## Boas práticas defensivas
- **Consultas parametrizadas:** separar instruções SQL de dados fornecidos pelo usuário para mitigar SQL Injection.
- **Validação de entrada no servidor:** tratar todo dado externo como não confiável.
- **Menor privilégio:** conceder a usuários, processos e serviços apenas as permissões estritamente necessárias.
- **Defesa em profundidade:** combinar camadas (firewall, autenticação forte, controle de acesso, atualização contínua e backups) em vez de depender de uma única barreira.
- **Armazenamento seguro de senhas:** nunca guardar senha em texto puro; usar hash com salt e algoritmo adequado para senhas.
- **Segurança por padrão (fail-secure):** em caso de erro, negar acesso por padrão e nunca expor stack traces ou segredos em respostas ao cliente.
- **Logs e auditoria:** registrar eventos relevantes (como falhas de login) sem registrar senhas ou tokens.
- **Escopo ético:** testes devem ocorrer somente em código, máquinas virtuais e servidores próprios ou expressamente autorizados.

## Referências conceituais
- **MITRE ATT&CK:** base de táticas e técnicas observadas em incidentes reais (ex.: `T1190` — *Exploit Public-Facing Application*, tática de Acesso Inicial).
- **OWASP Top 10:** catálogo de riscos mais críticos em aplicações web (ex.: *Injection* e *Broken Access Control*).
