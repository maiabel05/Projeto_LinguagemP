# Projeto_LinguagemProgramação
Projeto para a disciplina de Linguagem de Programação, 2º período do curso tecnólogo em Sistemas para Internet pelo IF Sertão PE - Campus Salgueiro.
------------------------------------------------------------------------------------------------------------------
Desenvolvido por: Maria Izabel Vasconcelos Maia
------------------------------------------------------------------------------------------------------------------
Nome do projeto: Sistema de gerenciamento de consumo de mídias de entretenimento.

------------------------------------------------------------------------------------------------------------------

Descrição do que se trata o projeto e qual o objetivo do sistema desenvolvido: O projeto consiste em uma aplicação desktop desenvolvida em Python com a persistência de dados em banco relacional SQLite. O objetivo é permitir que o usuário cadastre, organize e acompanhe seu histórico pessoal de consumo de mídias, independente do formato, aplicando todas as operações de um CRUD.

------------------------------------------------------------------------------------------------------------------

Qual problema que o sistema busca resolver?: A perca de controle de onde o usuário parou/pausou de assistir/consumir a obra, o esquecimento de títulos, e a falta de um local centralizado para armazenar resenhas críticas e opiniões do usuário. O sistema resolve o problema centralizando todo o histórico em um único catálogo local segmentado por estágio de consumo e com registros exatos para acompanhar de onde parou, assim centralizando em um único sistema algo que é utilizado em diversas plataformas direcionadas a apenas um tipo de mídia específica.

------------------------------------------------------------------------------------------------------------------

Quai tecnologias foram utilizadas?:
VSCode- Atuando como IDE(Ambiente de Desenvolvimento Integrado) do projeto, onde foi escrito, organizado e executado o projeto;
Python 3- Linguagem principal e obrigatória da disciplina, utilizada para toda a lógica de negócio, validações e interface de linha de comando;
SQLite- Sistema de banco de dados relacional embutido na biblioteca padrão do Python, utilizado para armazenar os registros de uma forma persistente sem necessidade de servidores externos;
Git e Github- Ferramentas utilizadas para controle de versão e hospedagem do projeto.

------------------------------------------------------------------------------------------------------------------

Quais são as funcionalidades implementadas?: 
Cadastramento de mídias (CREATE): Resgitro de mídias contendo título(obrigatório), formato(obrigatório, exemplo: Filme, livro, série, etc.), ano de lançamento, autor, status de consumo, progresso atual, nota pessoal e resenha opcional.
Consulta organizada por abas de status (READ): Listagem segmentada nas categorias de consumo (Quero consumir, em andamento, concluído, abandonado), além de visualização geral e busca filtrada.
Atualização de progresso e status (UPDATE): Edição de qualquer registro existente pelo ID, peermitir atualização do status de episódio/capítulo atual, mover a obra entre as categorias de status e adicionar ou editar resenhas e notas.
Exclusão segura (DELETE): Remoção permanente de registros a partir do ID, com etapa obrigatória de confirmação antes da exclusão definitiva dos dados.
Validação de entradas: Tratamento de impedir o cadastramento de obras com título em branco, ano digitado de forma incorreta (fora do padrão de 4 dígitos), notas fora deum intervalo entre 0 e 10 e opções inválidas nos menus.

------------------------------------------------------------------------------------------------------------------
Pré-requisitos para funcionamento do projeto:
- Possuir Python 3.10 ou versão superior instalada na máquina (nenhuma bibliotecca externa precisa ser instalada, pois o projeeto utiliza apenas módulos nativos).

Passo-a-passo para executar:
Clonar o repositório para o seu computador

------------------------------------------------------------------------------------------------------------------

Sobre o armazenamento de dados:
Os dados são armazenados localmente em um arquivo de banco de dados relacional chamado **_midia.db_**, gerenciado pelo SQLite.
Na primeira execução do programa, a função _criar_tabela()_ (localizada em _database.py_) verifica se o banco e a tabela _midias_ existem; caso contrário, os cria automaticamente com as seguintes colunas:
- ID (INTEGER PRIMARY KEY AUTOINCREMENT): Identificador único da obra.
- Titulo (TEXT NOT NULL); Título obrigatório da mídia.
- Formato (TEXT NOT NULL): Categoria obrigatória da mídia.
- Ano (INTEGER): Ano de lançamento.
- Autor (TEXT): Autor responsável pela mídia.
- Status (TEXT NOT NULL): Estágio atual de consumo.
- Progresso (TEXT): Marcação livre de onde o usuário parou.
- Nota (REAL): Avaliação numérica de 0.0 a 10.0.
- Resenha (TEXT): Texto livre e opcional para resenha crítica/opinião do usuário.

Todas as operações de inserção, alteração e exclusão executam _conn.conmit()_, garantindo que as informações permaneçam salvas mesmo após o encerramento do programa.

------------------------------------------------------------------------------------------------------------------
