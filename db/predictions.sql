CREATE TABLE predictions (
    id                      BIGSERIAL PRIMARY KEY,

    user_id                 UUID NOT NULL,

    encounter_id            VARCHAR(100) NOT NULL,

    predicted_local_goals   INTEGER,
    predicted_visitor_goals INTEGER,

    predicted_result        VARCHAR(10),

    predicted_classified    VARCHAR(10),

    awarded_points          INTEGER DEFAULT 0,

    created_at              TIMESTAMP NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_prediction_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_prediction_encounter
        FOREIGN KEY (encounter_id)
        REFERENCES encounters(id)
        ON DELETE CASCADE,

    CONSTRAINT uq_prediction
        UNIQUE (user_id, encounter_id),

    CONSTRAINT chk_pred_result
        CHECK (
            predicted_result IN ('LOCAL', 'VISITOR', 'DRAW')
        ),

    CONSTRAINT chk_pred_classified
        CHECK (
            predicted_classified IS NULL
            OR predicted_classified IN ('LOCAL', 'VISITOR')
        )
);