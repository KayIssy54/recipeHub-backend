from marshmallow import validate

from app.schemas import ma
from app.models.instruction import Instruction


class InstructionSchema(ma.SQLAlchemySchema):
    """
    Schema for Instruction objects.
    """

    class Meta:
        model = Instruction
        load_instance = True

    instruction_id = ma.auto_field(dump_only=True)

    step_number = ma.auto_field(required=True)

    step_description = ma.auto_field(
        required=True,
        validate=validate.Length(min=2)
    )


instruction_schema = InstructionSchema()
instructions_schema = InstructionSchema(many=True)