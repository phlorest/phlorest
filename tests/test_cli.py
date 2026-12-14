import shutil
import logging
import argparse

import pytest
from clldutils.clilib import ParserError

from phlorest.commands import check, contrib
from phlorest.__main__ import main
from phlorest import Dataset
from phlorest.cli_util import get_dataset


@pytest.fixture
def make_args():
    def args(**kw):
        return argparse.Namespace(log=logging.getLogger(__name__), **kw)
    return args


def test_get_dataset(make_args):
    try:
        get_dataset(make_args(dataset='', entry_point=None))
    except ParserError:
        pass


def test_check(dataset, make_args, caplog):
    check.run(make_args(with_R=False), dataset)
    assert len(caplog.records) >= 4


def test_contrib(dataset, make_args, capsys):
    contrib.run(make_args(format='pipe'), dataset)
    out, _ = capsys.readouterr()
    assert 'GitHub user' in out


def test_check_characters(tmp_repos, make_args):
    tmp_repos.joinpath('etc', 'characters.csv').write_text('a,b\n,', encoding='utf8')
    shutil.rmtree(tmp_repos / 'cldf')

    class DS(Dataset):
        dir = tmp_repos
        id = 'phy'

    check.run(make_args(with_R=False), DS())


def test_main(dataset):
    main(parsed_args=argparse.Namespace(dataset=dataset))
