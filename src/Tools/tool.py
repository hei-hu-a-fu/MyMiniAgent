import abc

from pydantic import BaseModel, ConfigDict, Field

from typing import Any, Type

class ToolArgs(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid", str_strip_whitespace=True
    )



class Tool[Args: ToolArgs](abc.ABC):
    type: str
    name: str
    description: str
    args: Type[Args]


    @abc.abstractmethod
    def run(self, args: Args):
        ...

    def execute(self, raw_args: dict[str, Any]):
        args_instance = self.args.model_validate(raw_args)
        return self.run(args_instance)

    def to_spec(self) -> dict:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.args.model_json_schema(),
            },
        }


class fakeToolParams(ToolArgs):
    call_times: int = Field(..., description="Number of times to call this tool")
    


class fakeTool(Tool[fakeToolParams]):
    type: str="function"
    name: str = "fakeTool"
    description: str = "A fake tool for testing purposes"
    args: Type[fakeToolParams]

    def run(self, args: fakeToolParams):
        for i in range(args.call_times):
            print(f"Running fake tool iteration {i + 1}")