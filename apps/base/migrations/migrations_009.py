from tortoise import connections


async def migrate():
    """为 FileCodes 增加上传者 IP 列（历史记录保持 NULL）。"""
    conn = connections.get("default")
    rows = await conn.execute_query_dict("PRAGMA table_info(filecodes)")
    if not any(row["name"] == "uploader_ip" for row in rows):
        await conn.execute_script(
            """
            ALTER TABLE filecodes ADD COLUMN uploader_ip VARCHAR(128);
            """
        )
