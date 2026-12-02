"""Validate the assertion keywords in the bundled schema. MIT licensed."""
import json
import re
from datetime import date, datetime

ANNOTATIONS = {'$schema', '$id', 'title', 'description', '$defs',
               'x-ref-collection', 'x-any-ref', 'x-jurisdiction-code'}
KEYWORDS = ANNOTATIONS | {'$ref', 'type', 'required', 'properties', 'additionalProperties',
                          'enum', 'const', 'pattern', 'format', 'minLength', 'minimum',
                          'minItems', 'maxItems', 'uniqueItems', 'items', 'anyOf', 'allOf', 'if', 'then', 'else'}
TYPES = {'object': (dict,), 'array': (list,), 'string': (str,), 'null': (type(None),),
         'boolean': (bool,), 'integer': (int,), 'number': (int, float)}


def validate_schema(value, schema, root=None, path='$', check=None):
    """Fail on unknown keywords and check declared references while traversing."""
    root = schema if root is None else root

    def visit(value, schema, path):
        assert not schema.keys() - KEYWORDS, ('Unsupported schema keywords', schema.keys() - KEYWORDS)
        if '$ref' in schema:
            target = root
            for part in schema['$ref'].removeprefix('#/').split('/'):
                target = target[part]
            visit(value, target, path)
        for subset in schema.get('allOf', []):
            visit(value, subset, path)
        if 'anyOf' in schema:
            for option in schema['anyOf']:
                try:
                    visit(value, option, path)
                    break
                except AssertionError:
                    continue
            else:
                raise AssertionError((path, 'anyOf'))
        if 'if' in schema:
            try:
                visit(value, schema['if'], path)
            except AssertionError:
                branch = 'else'
            else:
                branch = 'then'
            if branch in schema:
                visit(value, schema[branch], path)
        if 'type' in schema:
            types = schema['type'] if isinstance(schema['type'], list) else [schema['type']]
            assert any(type(value) in TYPES[t] for t in types), (path, 'type')
        if 'enum' in schema:
            assert value in schema['enum'], (path, 'enum')
        if 'const' in schema:
            assert value == schema['const'], (path, 'const')
        if isinstance(value, str):
            assert len(value) >= schema.get('minLength', 0), (path, 'minLength')
            if 'pattern' in schema:
                assert re.search(schema['pattern'], value), (path, 'pattern')
            if 'format' in schema:
                try:
                    if schema['format'] == 'date':
                        assert date.fromisoformat(value).isoformat() == value
                    elif schema['format'] == 'date-time':
                        assert re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)', value)
                        datetime.fromisoformat(value)
                    else:
                        raise AssertionError((path, 'unsupported format', schema['format']))
                except ValueError as error:
                    raise AssertionError((path, 'format')) from error
        if type(value) in (int, float) and 'minimum' in schema:
            assert value >= schema['minimum'], (path, 'minimum')
        if isinstance(value, list):
            assert schema.get('minItems', 0) <= len(value) <= schema.get('maxItems', len(value)), (path, 'item count')
            if schema.get('uniqueItems'):
                assert len(set(json.dumps(v, sort_keys=True) for v in value)) == len(value), (path, 'uniqueItems')
            if 'items' in schema:
                for index, item in enumerate(value):
                    visit(item, schema['items'], f'{path}[{index}]')
        if isinstance(value, dict):
            assert set(schema.get('required', [])) <= value.keys(), (path, 'required')
            props = schema.get('properties', {})
            for key, item in value.items():
                subpath = f'{path}.{key}'
                if key in props:
                    visit(item, props[key], subpath)
                elif schema.get('additionalProperties') is False:
                    raise AssertionError((subpath, 'additionalProperties'))
                elif isinstance(schema.get('additionalProperties'), dict):
                    visit(item, schema['additionalProperties'], subpath)
        if check and value is not None:
            check(value, schema, path)

    visit(value, schema, path)
