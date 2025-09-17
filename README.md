# Elasticsearch for Open edX (Tutor Plugin)

This is a plugin for [Tutor](https://docs.tutor.edly.io) 20+ (Open edX "Teak" release) that overrides the default Meilisearch engine and replaces it with the legacy Elasticsearch engine, for the purposes of testing backwards compatibility.

## Example usage

```
pip install -e ./tutor-contrib-elasticsearch-legacy
tutor plugins enable elasticsearch
tutor dev start lms cms mfe
tutor dev stop meilisearch
tutor dev exec cms ./manage.py cms reindex_course --active
```

## License

This work is licensed under the terms of the [GNU Affero General Public License (AGPL)](https://github.com/open-craft/tutor-contrib-elasticsearch-legacy/blob/master/LICENSE.txt).
