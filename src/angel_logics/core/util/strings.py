class StringUtils:

    @staticmethod
    def split_sub(string: str) -> str:
        first_index = 0
        last_index = len(string) - 1

        chseq = list(string)
        while last_index > first_index:
            first_index += 1
            if chseq[first_index] == "(":
                break
        while last_index > first_index:
            if chseq[last_index] == ")":
                break
            last_index -= 1
        return string[first_index + 1: last_index]

    @staticmethod
    def extract_sub_expression(string_expr: str) -> list[str]:
        left: int = 0
        expr_frag: list[str] = []
        index: int = 0
        start_index: int = 0
        while index < len(string_expr):
            if string_expr[index] == "(":
                if left == 0:
                    start_index = index
                left += 1
            if string_expr[index] == ")":
                if left == 1:
                    expr_frag.append(string_expr[start_index + 1:index])
                left -= 1
            index += 1
        return expr_frag

    @staticmethod
    def normalize_string(string: str) -> str:
        return " ".join(string.replace("\n", " ").replace("\t", " ").split())