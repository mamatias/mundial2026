CREATE TABLE encounters (
    id                      VARCHAR(100) PRIMARY KEY,

    round_name              VARCHAR(100) NOT NULL,
    round_num               INTEGER,

    match_date              DATE NOT NULL,
    match_time              VARCHAR(50),

    team_local              VARCHAR(100) NOT NULL,
    team_visitor            VARCHAR(100) NOT NULL,

    group_code              VARCHAR(20),

    venue                   VARCHAR(200),

    local_goals             INTEGER,
    visitor_goals           INTEGER,

    actual_result           VARCHAR(10),
    actual_classified       VARCHAR(10),

    created_at              TIMESTAMP NOT NULL DEFAULT NOW(),

    CONSTRAINT chk_result
        CHECK (
            actual_result IS NULL
            OR actual_result IN ('LOCAL', 'VISITOR', 'DRAW')
        ),

    CONSTRAINT chk_classified
        CHECK (
            actual_classified IS NULL
            OR actual_classified IN ('LOCAL', 'VISITOR')
        )
);