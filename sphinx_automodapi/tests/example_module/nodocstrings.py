"""
A module with some objects lacking docstrings, used to test the
``automodapi_warn_missing_docstring`` option.
"""

__all__ = ['documented_function', 'undocumented_function',
           'PartlyDocumented']


def documented_function():
    """
    A function with a docstring.
    """


def undocumented_function():
    pass


class PartlyDocumented:
    """
    A class with a docstring, but some undocumented members.
    """

    def documented_method(self):
        """
        A method with a docstring.
        """

    def undocumented_method(self):
        pass

    @property
    def undocumented_property(self):
        return 1
