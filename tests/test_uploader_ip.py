"""上传者 IP 落库与后台详情可见性。"""

import pytest

from tests.test_admin_write_paths import _login


@pytest.mark.asyncio
async def test_uploader_ip_is_stored_and_exposed_in_admin_detail(initialized_client):
    client = initialized_client

    uploaded = await client.post(
        "/share/text/",
        data={"text": "ip audit probe", "expire_value": 1, "expire_style": "day"},
    )
    assert uploaded.status_code == 200, uploaded.text
    upload_detail = uploaded.json()["detail"]
    expected_ip = upload_detail["ip"]
    code = upload_detail["code"]

    token = await _login(client)
    headers = {"Authorization": f"Bearer {token}"}

    listed = await client.get(
        "/admin/file/list", params={"keyword": code}, headers=headers
    )
    assert listed.status_code == 200, listed.text
    rows = listed.json()["detail"]["data"]
    assert len(rows) == 1, rows
    assert rows[0]["uploader_ip"] == expected_ip

    detail = await client.get(
        "/admin/file/detail", params={"id": rows[0]["id"]}, headers=headers
    )
    assert detail.status_code == 200, detail.text
    assert detail.json()["detail"]["uploader_ip"] == expected_ip
