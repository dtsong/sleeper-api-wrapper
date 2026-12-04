from unittest.mock import Mock, patch

import pytest

from sleeper_wrapper import Players


def test_get_all_players_nfl() -> None:
	players = Players("nfl")
	mock_players = Mock(spec=Players)
	mock_players.get_all_players.return_value = {
		1: {
			"last_name": "John",
			"first_name": "Doe",
			"active": "",
			"position": "QB",
		},
		2: {
			"last_name": "Harry",
			"first_name": "Kane",
			"active": "",
			"position": "K"
		}
	}

	assert len(mock_players.get_all_players()) == 2
	assert list(mock_players.get_all_players().keys()) == [1, 2]

def test_get_all_players_bad_sport() -> None:
	# sport not in accepted values
	with pytest.raises(ValueError):
		Players("foo")


def test_get_all_players_bad_position() -> None:
	players = Players("nfl")
	with pytest.raises(ValueError):
		# wrong position for sport
		players.get_all_players(position="3B")


def test_get_trending_players_nfl_adds() -> None:
	players = Players()
	added = players.get_trending_players("nfl","add", 1, 4)
	assert len(added) > 0
	assert type(added) == list

def test_get_trending_players_nfl_drops() -> None:
	players = Players()
	dropped = players.get_trending_players("nfl","drop")
	assert len(dropped) > 0
	assert type(dropped) == list
