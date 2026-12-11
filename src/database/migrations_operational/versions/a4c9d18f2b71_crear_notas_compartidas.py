"""Crear notas compartidas.

Revision ID: a4c9d18f2b71
Revises: 2eccb0bed24e
"""

from alembic import op
import sqlalchemy as sa


revision = "a4c9d18f2b71"
down_revision = "2eccb0bed24e"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "notas_compartidas",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("contenido", sa.Text(), nullable=False),
        sa.Column(
            "estado",
            sa.String(length=20),
            nullable=False,
            server_default="pendiente",
        ),
        sa.Column("usuario_creacion_id", sa.Integer(), nullable=False),
        sa.Column("usuario_modificacion_id", sa.Integer(), nullable=True),
        sa.Column(
            "fecha_creacion",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
        sa.Column(
            "fecha_modificacion",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
        sa.CheckConstraint(
            "estado IN ('hecha', 'pendiente', 'bloqueada')",
            name="ck_nota_estado",
        ),
        sa.ForeignKeyConstraint(
            ["usuario_creacion_id"],
            ["usuarios_referencia.id"],
        ),
        sa.ForeignKeyConstraint(
            ["usuario_modificacion_id"],
            ["usuarios_referencia.id"],
        ),
    )

    op.create_index(
        "ix_notas_compartidas_usuario_creacion_id",
        "notas_compartidas",
        ["usuario_creacion_id"],
    )

    op.create_index(
        "ix_notas_estado_fecha",
        "notas_compartidas",
        ["estado", "fecha_creacion"],
    )


def downgrade():
    op.drop_index("ix_notas_estado_fecha", table_name="notas_compartidas")
    op.drop_index(
        "ix_notas_compartidas_usuario_creacion_id",
        table_name="notas_compartidas",
    )
    op.drop_table("notas_compartidas")