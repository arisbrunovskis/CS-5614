USE ChessPGNDatabase;

-- Show all tables in the database.
SHOW TABLES;

-- Show each table's structure.
DESCRIBE Users;
DESCRIBE Opponents;
DESCRIBE Openings;
DESCRIBE TimeControls;
DESCRIBE Events;
DESCRIBE Games;

-- Display all stored games.
SELECT *
FROM Games;

-- Display games with readable information from related tables.
SELECT
    g.GameID,
    u.Username,
    o.OpponentName,
    o.Platform,
    op.OpeningName,
    op.ECOCode,
    tc.TimeControlName,
    e.EventName,
    g.GameDate,
    g.PlayerColor,
    g.Result,
    g.UserRating,
    g.OpponentRating,
    g.NumberOfMoves,
    g.Termination
FROM Games AS g
JOIN Users AS u
    ON g.UserID = u.UserID
JOIN Opponents AS o
    ON g.OpponentID = o.OpponentID
LEFT JOIN Openings AS op
    ON g.OpeningID = op.OpeningID
LEFT JOIN TimeControls AS tc
    ON g.TimeControlID = tc.TimeControlID
LEFT JOIN Events AS e
    ON g.EventID = e.EventID
ORDER BY g.GameDate DESC;

-- Find games against one opponent.
SELECT
    g.GameID,
    o.OpponentName,
    g.GameDate,
    g.Result
FROM Games AS g
JOIN Opponents AS o
    ON g.OpponentID = o.OpponentID
WHERE o.OpponentName = 'KnightMaster22';

-- Find games using the Sicilian Defense.
SELECT
    g.GameID,
    op.OpeningName,
    g.PlayerColor,
    g.Result
FROM Games AS g
JOIN Openings AS op
    ON g.OpeningID = op.OpeningID
WHERE op.OpeningName = 'Sicilian Defense';

-- Count wins, losses, and draws.
SELECT
    Result,
    COUNT(*) AS NumberOfGames
FROM Games
GROUP BY Result
ORDER BY NumberOfGames DESC;

-- Calculate the user's overall record.
SELECT
    SUM(Result = 'Win') AS Wins,
    SUM(Result = 'Loss') AS Losses,
    SUM(Result = 'Draw') AS Draws,
    COUNT(*) AS TotalGames
FROM Games;

-- Display every game's complete PGN.
SELECT
    GameID,
    PGNText
FROM Games;