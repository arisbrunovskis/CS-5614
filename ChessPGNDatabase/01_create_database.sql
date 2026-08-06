DROP DATABASE IF EXISTS ChessPGNDatabase;
CREATE DATABASE ChessPGNDatabase;
USE ChessPGNDatabase;

CREATE TABLE Users (
    UserID INT AUTO_INCREMENT,
    Username VARCHAR(50) NOT NULL,
    Email VARCHAR(100) NOT NULL,
    PasswordHash VARCHAR(255) NOT NULL,
    DateCreated DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT pk_users PRIMARY KEY (UserID),
    CONSTRAINT uq_users_username UNIQUE (Username),
    CONSTRAINT uq_users_email UNIQUE (Email)
);

CREATE TABLE Opponents (
    OpponentID INT AUTO_INCREMENT,
    OpponentName VARCHAR(100) NOT NULL,
    Platform VARCHAR(50),

    CONSTRAINT pk_opponents PRIMARY KEY (OpponentID),
    CONSTRAINT uq_opponent_platform
        UNIQUE (OpponentName, Platform)
);

CREATE TABLE Openings (
    OpeningID INT AUTO_INCREMENT,
    OpeningName VARCHAR(150) NOT NULL,
    ECOCode VARCHAR(10),

    CONSTRAINT pk_openings PRIMARY KEY (OpeningID)
);

CREATE TABLE TimeControls (
    TimeControlID INT AUTO_INCREMENT,
    TimeControlName VARCHAR(50) NOT NULL,
    InitialTimeSeconds INT NOT NULL,
    IncrementSeconds INT NOT NULL DEFAULT 0,

    CONSTRAINT pk_time_controls PRIMARY KEY (TimeControlID),
    CONSTRAINT chk_initial_time
        CHECK (InitialTimeSeconds >= 0),
    CONSTRAINT chk_increment
        CHECK (IncrementSeconds >= 0)
);

CREATE TABLE Events (
    EventID INT AUTO_INCREMENT,
    EventName VARCHAR(150) NOT NULL,
    Site VARCHAR(100),

    CONSTRAINT pk_events PRIMARY KEY (EventID)
);

CREATE TABLE Games (
    GameID INT AUTO_INCREMENT,
    UserID INT NOT NULL,
    OpponentID INT NOT NULL,
    OpeningID INT,
    TimeControlID INT,
    EventID INT,
    GameDate DATE,
    PlayerColor VARCHAR(5) NOT NULL,
    Result VARCHAR(4) NOT NULL,
    UserRating INT,
    OpponentRating INT,
    NumberOfMoves INT,
    Termination VARCHAR(100),
    PGNText TEXT NOT NULL,
    DateImported DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT pk_games PRIMARY KEY (GameID),

    CONSTRAINT fk_games_user
        FOREIGN KEY (UserID)
        REFERENCES Users(UserID),

    CONSTRAINT fk_games_opponent
        FOREIGN KEY (OpponentID)
        REFERENCES Opponents(OpponentID),

    CONSTRAINT fk_games_opening
        FOREIGN KEY (OpeningID)
        REFERENCES Openings(OpeningID),

    CONSTRAINT fk_games_time_control
        FOREIGN KEY (TimeControlID)
        REFERENCES TimeControls(TimeControlID),

    CONSTRAINT fk_games_event
        FOREIGN KEY (EventID)
        REFERENCES Events(EventID),

    CONSTRAINT chk_player_color
        CHECK (PlayerColor IN ('White', 'Black')),

    CONSTRAINT chk_result
        CHECK (Result IN ('Win', 'Loss', 'Draw')),

    CONSTRAINT chk_user_rating
        CHECK (UserRating IS NULL OR UserRating >= 0),

    CONSTRAINT chk_opponent_rating
        CHECK (OpponentRating IS NULL OR OpponentRating >= 0),

    CONSTRAINT chk_number_of_moves
        CHECK (NumberOfMoves IS NULL OR NumberOfMoves >= 0)
);