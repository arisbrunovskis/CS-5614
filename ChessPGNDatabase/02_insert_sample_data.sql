USE ChessPGNDatabase;


INSERT INTO Users (Username, Email, PasswordHash)
VALUES
('ArisChess','aris@example.com','sample_hash_1'),
('TestPlayer','test@example.com','sample_hash_2'),
('DemoUser','demo@example.com','sample_hash_3'),
('VTPlayer','vt@example.com','sample_hash_4'),
('ChessFan','fan@example.com','sample_hash_5');

INSERT INTO Opponents (OpponentName, Platform)
VALUES
('Player01','Chess.com'),
('Player02','Lichess'),
('Player03','Chess.com'),
('Player04','Lichess'),
('Player05','Chess.com'),
('Player06','Lichess'),
('Player07','Chess.com'),
('Player08','Lichess'),
('Player09','Chess.com'),
('Player10','Lichess'),
('Player11','Chess.com'),
('Player12','Lichess'),
('Player13','Chess.com'),
('Player14','Lichess'),
('Player15','Chess.com'),
('Player16','Lichess'),
('Player17','Chess.com'),
('Player18','Lichess'),
('Player19','Chess.com'),
('Player20','Lichess'),
('Player21','Chess.com'),
('Player22','Lichess'),
('Player23','Chess.com'),
('Player24','Lichess'),
('Player25','Chess.com'),
('Player26','Lichess'),
('Player27','Chess.com'),
('Player28','Lichess'),
('Player29','Chess.com'),
('Player30','Lichess');


INSERT INTO Openings (OpeningName,ECOCode)
VALUES
('Sicilian Defense','B20'),
('Queen''s Gambit','D06'),
('Italian Game','C50'),
('French Defense','C00'),
('Caro-Kann Defense','B10'),
('English Opening','A10'),
('King''s Indian Defense','E60'),
('Scandinavian Defense','B01'),
('London System','D02'),
('Pirc Defense','B07');

INSERT INTO TimeControls (StartingSeconds, IncrementSeconds, TimeControlType)
VALUES
(60,0,'Bullet'),
(180,0,'Blitz'),
(300,5,'Blitz'),
(600,0,'Rapid'),
(900,10,'Rapid');

INSERT INTO Events (EventName,Site)
VALUES
('Chess.com Rated Game','Chess.com'),
('Lichess Rated Game','Lichess'),
('Virginia Tech Chess Club','Blacksburg, VA'),
('Weekend Arena','Online'),
('Practice Match','Local');

INSERT INTO Games (
UserID,OpponentID,OpeningID,TimeControlID,EventID,
GameDate,PlayerColor,Result,UserRating,OpponentRating,
NumberOfMoves,Termination,PGNText)
VALUES
(1,1,1,1,1,'2026-07-01','White','1-0',2201,2181,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player01"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,2,2,2,2,'2026-07-02','Black','0-1',2202,2182,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player02"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,3,3,3,3,'2026-07-03','White','1/2-1/2',2203,2183,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player03"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,4,4,4,4,'2026-07-04','Black','1-0',2204,2184,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player04"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,5,5,5,5,'2026-07-05','White','0-1',2200,2185,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player05"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,6,6,1,1,'2026-07-06','Black','1/2-1/2',2201,2186,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player06"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,7,7,2,2,'2026-07-07','White','1-0',2202,2187,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player07"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,8,8,3,3,'2026-07-08','Black','0-1',2203,2188,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player08"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,9,9,4,4,'2026-07-09','White','1/2-1/2',2204,2180,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player09"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,10,10,5,5,'2026-07-10','Black','1-0',2200,2181,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player10"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,11,1,1,1,'2026-07-11','White','0-1',2201,2182,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player11"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,12,2,2,2,'2026-07-12','Black','1/2-1/2',2202,2183,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player12"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,13,3,3,3,'2026-07-13','White','1-0',2203,2184,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player13"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,14,4,4,4,'2026-07-14','Black','0-1',2204,2185,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player14"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,15,5,5,5,'2026-07-15','White','1/2-1/2',2200,2186,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player15"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,16,6,1,1,'2026-07-16','Black','1-0',2201,2187,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player16"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,17,7,2,2,'2026-07-17','White','0-1',2202,2188,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player17"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,18,8,3,3,'2026-07-18','Black','1/2-1/2',2203,2180,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player18"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,19,9,4,4,'2026-07-19','White','1-0',2204,2181,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player19"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,20,10,5,5,'2026-07-20','Black','0-1',2200,2182,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player20"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,21,1,1,1,'2026-07-21','White','1/2-1/2',2201,2183,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player21"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,22,2,2,2,'2026-07-22','Black','1-0',2202,2184,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player22"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,23,3,3,3,'2026-07-23','White','0-1',2203,2185,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player23"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,24,4,4,4,'2026-07-24','Black','1/2-1/2',2204,2186,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player24"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,25,5,5,5,'2026-07-25','White','1-0',2200,2187,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player25"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,26,6,1,1,'2026-07-26','Black','0-1',2201,2188,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player26"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,27,7,2,2,'2026-07-27','White','1/2-1/2',2202,2180,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player27"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2'),
(1,28,8,3,3,'2026-07-28','Black','1-0',2203,2181,2,'Checkmate','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player28"]\n[Result "1-0"]\n\n1. e4 e5 1-0'),
(1,29,9,4,4,'2026-07-29','White','0-1',2204,2182,2,'Resignation','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player29"]\n[Result "0-1"]\n\n1. e4 e5 0-1'),
(1,30,10,5,5,'2026-07-30','Black','1/2-1/2',2200,2183,2,'Draw by agreement','[Event "Sample"]\n[White "ArisChess"]\n[Black "Player30"]\n[Result "1/2-1/2"]\n\n1. e4 e5 1/2-1/2');