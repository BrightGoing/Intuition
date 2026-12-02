from pathlib import Path
from unittest.mock import MagicMock

import pytest
from faker import Faker

from intuition_cli.utils.file_management import *


def create_dummy(path: Path, faker: Faker) -> Path:
    target_dir = path / faker.unique.word()
        
    for _ in range(6):
        dir_name = faker.unique.word()
        file_name = faker.unique.word() + ".txt"
        sub_dir = target_dir / dir_name
        sub_dir.mkdir(parents=True)
        (sub_dir / file_name).write_text("dummy")
    
    return target_dir
    
def test_clean_directory(tmp_path: Path, faker: Faker, monkeypatch: pytest.MonkeyPatch) -> None:
    #Path型を渡したときのテスト
    target_dir = create_dummy(tmp_path, faker)
    
    clean_directory(target_dir)
    
    assert not target_dir.exists()

    #文字列をパスとして渡したときのテスト
    target_dir = create_dummy(tmp_path, faker)
    
    clean_directory(str(target_dir))
    
    assert not target_dir.exists()
    
    #存在しないフォルダのパスを渡したときのテスト
    not_exist_dir = tmp_path / "NOT_EXIST"
    
    with pytest.raises(FileNotFoundError):
        clean_directory(not_exist_dir)
    
    assert not not_exist_dir.exists()

    #フォルダの削除権限をなくしたときのテスト
    target_dir = create_dummy(tmp_path, faker)
    
    with monkeypatch.context() as m:
        m.setattr(
            "intuition_cli.utils.file_management.rmtree",
            MagicMock(side_effect=PermissionError("Access denied")),
        )
        with pytest.raises(PermissionError):
            clean_directory(target_dir)
    
    #ファイルを渡したときのテスト
    file = tmp_path / "file.txt"
    file.write_text("")
    
    with pytest.raises(NotADirectoryError):
        clean_directory(file)
    
    assert file.exists()
    