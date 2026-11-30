# Módulo de persistência que isola todas as operações SQL do CRUD (Create, Read, Update, Delete).
from database import connect_db

# Insere um novo registro de mídia no banco aplicando limpeza de espaços extras nas entradas de texto.
def criar_midia(
        titulo: str,
        formato: str,
        ano: int | None,
        autor: str,
        status: str,
        progresso: str,
        nota: float | None,
        resenha: str,
):
    conn = connect_db()
    cursor = conn.cursor()

    # Utiliza placeholders (?) para prevenir injeção de SQL e garantir a tipagem segura dos dados.
    cursor.execute("""
    INSERT INTO midias (titulo, formato, ano, autor, status, progresso, nota, resenha)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (titulo.strip(), formato, ano, autor.strip(), status, progresso.strip(), nota, resenha.strip()),
    )

    conn.commit()
    conn.close()

# Filtra os registros cadastrados pela categoria da mídia (Livro, Filme, Série, etc.) e pelo termo de pesquisa.
def listar_por_formato(formato: str, termo: str = "") -> list:
    conn = connect_db()
    cursor = conn.cursor()

    # Aplica busca parcial (LIKE) quando há termo digitado ou retorna todas as obras daquele formato.
    if termo.strip():
        cursor.execute("""
        SELECT * FROM midias
        WHERE formato = ? AND titulo LIKE ?
        ORDER BY atualizado_em DESC, titulo ASC
        """, (formato, f"%{termo.strip()}%"))
    else:
        cursor.execute("""
        SELECT * FROM midias
        WHERE formato = ?
        ORDER BY atualizado_em DESC, titulo ASC
        """, (formato,))

    resultados = cursor.fetchall()
    conn.close()
    return resultados

# Consulta as obras filtrando por status (ou retorna todas na aba geral) e aplica busca parcial por título.
def listar_status(status: str | None = None, termo: str = "") -> list:
    conn = connect_db()
    cursor = conn.cursor()

    # Filtra por um status específico quando não está na aba geral ("Todas"/"Todos").
    if status and status not in ("Todas", "Todos"):
        if termo.strip():
            cursor.execute("""
            SELECT * FROM midias
            WHERE status = ? AND titulo LIKE ?
            ORDER BY atualizado_em DESC, titulo ASC
            """, (status, f"%{termo.strip()}%"))
        else:
            cursor.execute("""
            SELECT * FROM midias
            WHERE status = ?
            ORDER BY atualizado_em DESC, titulo ASC
            """, (status,))
    else:
        # Exibe todo o acervo cadastrado, aplicando apenas o filtro de pesquisa caso esteja preenchido.
        if termo.strip():
            cursor.execute("""
            SELECT * FROM midias
            WHERE titulo LIKE ?
            ORDER BY atualizado_em DESC, titulo ASC
            """, (f"%{termo.strip()}%",))
        else:
            cursor.execute("""
            SELECT * FROM midias
            ORDER BY atualizado_em DESC, titulo ASC
            """)

    resultados = cursor.fetchall()
    conn.close()
    return resultados

# Recupera os dados completos de uma única obra a partir do seu ID para preencher o formulário de edição.
def buscar_por_id(midia_id: int):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM midias
    WHERE id = ?
    """, (midia_id,))

    midia = cursor.fetchone()
    conn.close()
    return midia

# Atualiza as informações de uma obra existente e renova automaticamente o carimbo de data/hora (atualizado_em).
def atualizar_midia(
        midia_id: int,
        titulo: str,
        formato: str,
        ano: int | None,
        autor: str,
        status: str,
        progresso: str,
        nota: float | None,
        resenha: str,
):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE midias
    SET titulo = ?, formato = ?, ano = ?, autor = ?, status = ?, progresso = ?, nota = ?, resenha = ?, atualizado_em = CURRENT_TIMESTAMP
    WHERE id = ?
    """,
    (titulo.strip(), formato, ano, autor.strip(), status, progresso.strip(), nota, resenha.strip(), midia_id)
    )

    conn.commit()
    conn.close()

# Remove permanentemente um registro específico do banco de dados a partir do seu identificador único.
def deletar_midia(midia_id: int):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM midias
    WHERE id = ?
    """, (midia_id,))

    conn.commit()
    conn.close()