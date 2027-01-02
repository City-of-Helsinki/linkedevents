# Changelog

## [4.0.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v4.0.2...linkedevents-v4.0.3) (2027-01-02)


### Dependencies

* Bump sqlparse from 0.6.0 to 0.6.1 ([c86c358](https://github.com/City-of-Helsinki/linkedevents/commit/c86c3580cf1fc2739da49bb33fed2306860d36f5))

## [4.0.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v4.0.1...linkedevents-v4.0.2) (2026-12-15)


### Bug Fixes

* Preserve false time flags when unrelated fields change ([05b03a3](https://github.com/City-of-Helsinki/linkedevents/commit/05b03a305c31bbc749039dade04f82fd1ef1cd56))
* Reserve time flags when the corresponding time field is unchanged ([d755c58](https://github.com/City-of-Helsinki/linkedevents/commit/d755c5843d97d964dd07215dd460bb66b1742004))
* Set the flags before the inherited save ([7b8b206](https://github.com/City-of-Helsinki/linkedevents/commit/7b8b2062a47ad72a86469b459fe7e4756ee52d92))
* Update has_end_time when updating end_time from Django admin ([7cd266f](https://github.com/City-of-Helsinki/linkedevents/commit/7cd266f6c91b22b17c8f550553e7d7b934443831))


### Dependencies

* Bump django from 5.2.17 to 5.2.20 ([7518b87](https://github.com/City-of-Helsinki/linkedevents/commit/7518b872f0ad8e5fb8c3b7ad7a49b7b8eb77e3ee))

## [4.0.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v4.0.0...linkedevents-v4.0.1) (2026-12-11)


### Bug Fixes

* Include sub-organizations in organization child/parent filters ([90185c1](https://github.com/City-of-Helsinki/linkedevents/commit/90185c1086a3e0ee80504197f57ed27dd051f325))
* Include sub-organizations in organization create response ([00511bf](https://github.com/City-of-Helsinki/linkedevents/commit/00511bf4f027aeef0ed94a66dd5c5334117e5314))

## [4.0.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.33.1...linkedevents-v4.0.0) (2026-12-10)


### ⚠ BREAKING CHANGES

* remove deprecated Elasticsearch-based search API endpoint

### Features

* Remove deprecated Elasticsearch-based search API endpoint ([758bbac](https://github.com/City-of-Helsinki/linkedevents/commit/758bbacf72f3fc567799630320d04f1e19ac49fc))

## [3.33.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.33.0...linkedevents-v3.33.1) (2026-11-23)


### Dependencies

* Bump soupsieve from 2.9 to 4.0 ([4e3781c](https://github.com/City-of-Helsinki/linkedevents/commit/4e3781c49da5174cd88fc51dce10a15108915db1))

## [3.33.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.32.3...linkedevents-v3.33.0) (2026-11-13)


### Features

* Show financial admin roles in Django user admin ([c9a0f12](https://github.com/City-of-Helsinki/linkedevents/commit/c9a0f1261d70c5af20be35eb4872cbd9b6963d6d))


### Bug Fixes

* Preserve deployment prefix in API documentation links ([7b867db](https://github.com/City-of-Helsinki/linkedevents/commit/7b867db031de09a76fbd389318f4a5193b8116bc))
* Restore API documentation with ReDoc 3 module support ([52ab767](https://github.com/City-of-Helsinki/linkedevents/commit/52ab7672e7b1b69b4c1e9ef34a3eec887e534fa5))

## [3.32.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.32.2...linkedevents-v3.32.3) (2026-11-10)


### Dependencies

* Bump authlib from 1.7.2 to 1.9.1 ([71693c8](https://github.com/City-of-Helsinki/linkedevents/commit/71693c868fc18b48d9a1c5620b5989ec4631bc3d))
* Bump django-helusers from 1.3.0 to 1.3.2 ([0026516](https://github.com/City-of-Helsinki/linkedevents/commit/002651635b54d8ba2f397c4b62a5c76de4dea947))
* Bump djangorestframework from 3.17.2 to 3.18.2 ([8ad05f2](https://github.com/City-of-Helsinki/linkedevents/commit/8ad05f2bc38aff50db4817e62bd5c9c7e53ad2f2))
* Bump joserfc from 1.7.1 to 1.7.6 ([86b310a](https://github.com/City-of-Helsinki/linkedevents/commit/86b310a067fcc728ed8a5769c40818179efee3cc))
* Bump oauthlib from 4.0.0 to 4.0.1 ([8e60f05](https://github.com/City-of-Helsinki/linkedevents/commit/8e60f056146883a430c5269e207fd415ded54575))
* Bump setuptools from 83.0.0 to 84.1.0 ([16636fb](https://github.com/City-of-Helsinki/linkedevents/commit/16636fbe8cb67d54fb30b475f4e0f2d70efcb625))
* Bump social-auth-core from 5.0.2 to 6.2.0 ([ab61ece](https://github.com/City-of-Helsinki/linkedevents/commit/ab61ecee21b4fa3fe12c9603a629e327a68bba06))


### Documentation

* Remove manual origin_id requirement removal ([dce0921](https://github.com/City-of-Helsinki/linkedevents/commit/dce09210c0ae7399a8b885e82d2ae175f09d3dd6))

## [3.32.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.32.1...linkedevents-v3.32.2) (2026-10-23)


### Bug Fixes

* Bump uv version to 0.13.5 ([898467c](https://github.com/City-of-Helsinki/linkedevents/commit/898467c6da5c44b3587a0dfc477bcc443646aae5))


### Dependencies

* Bump certifi from 2026.5.20 to 2026.10.19 ([3cd4997](https://github.com/City-of-Helsinki/linkedevents/commit/3cd4997718fe9ab8877dce3ecdb084f437c948a3))
* Bump pillow from 12.3.0 to 13.0.0 ([60b97ff](https://github.com/City-of-Helsinki/linkedevents/commit/60b97ff745cfcf2b7caa91e7c6ac8e629ee90629))

## [3.32.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.32.0...linkedevents-v3.32.1) (2026-10-21)


### Bug Fixes

* Ignore query params in _retrieve_ids ([0be46de](https://github.com/City-of-Helsinki/linkedevents/commit/0be46de1434639ce81fb4e7a59e4dd0010268795))


### Dependencies

* Bump social-auth-core from 5.0.0 to 5.0.2 ([fb0405c](https://github.com/City-of-Helsinki/linkedevents/commit/fb0405cbd6843fab97316010ed6ba7e7ab90e78e))

## [3.32.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.31.1...linkedevents-v3.32.0) (2026-10-13)


### Features

* Change uwsgi harakiri to 60 and timeout to 75 ([0a34b99](https://github.com/City-of-Helsinki/linkedevents/commit/0a34b994f7ac3d508ac9d5f2b0b3c9588b1990b9))
* Wrap event update to inside a transaction ([8869487](https://github.com/City-of-Helsinki/linkedevents/commit/8869487af5bb7145fff623ce5c85e599c9a1b1dd))


### Bug Fixes

* Handle empty event caches without logging errors ([49d69e3](https://github.com/City-of-Helsinki/linkedevents/commit/49d69e305229330f331fae0c6cae9dadf7ebba0d))
* Use local event date for refund deadlines ([74714ff](https://github.com/City-of-Helsinki/linkedevents/commit/74714ff31c71556434ea0d899bbea877f7e341d4))


### Performance Improvements

* Avoid deferred fields in signups export ([46a97a5](https://github.com/City-of-Helsinki/linkedevents/commit/46a97a5a7d9ec3a8184efd32a848c8c8e7ccca7d))
* Avoid N+1 queries for offer price groups ([969e6c2](https://github.com/City-of-Helsinki/linkedevents/commit/969e6c23070dd26115a1d9ab0ebe9866af6afbd8))
* Avoid N+1 relation lookups in bulk updates ([092d75e](https://github.com/City-of-Helsinki/linkedevents/commit/092d75eb697b818702cdc7b0ccc71743b2dc3550))
* Avoid repeated organization queries during event serialization ([6abba21](https://github.com/City-of-Helsinki/linkedevents/commit/6abba2116183693ea24deb525a8e4e22d743e0b4))
* Optimize KeywordSetViewSet queries to prevent N+1 issues ([a2f5b06](https://github.com/City-of-Helsinki/linkedevents/commit/a2f5b06cb75e696f62dbfa708165e45623d65e95))
* Optimize organization related field queries ([540c3af](https://github.com/City-of-Helsinki/linkedevents/commit/540c3af19fa5536fba68a01f04101bbc453c644c))
* Optimize registration event keyword queries ([976e9e3](https://github.com/City-of-Helsinki/linkedevents/commit/976e9e312ed7133939a60047fe942a359b3c7cc9))
* Optimize SignUp queryset to reduce N+1 queries ([773408c](https://github.com/City-of-Helsinki/linkedevents/commit/773408cb852b53887615b8e902f5bbf1e4f21325))
* Prevent N+1 queries for expanded audience keywords ([f3402ba](https://github.com/City-of-Helsinki/linkedevents/commit/f3402baa2c45c04298d1cbf6b819fa8f9516b503))


### Dependencies

* Bump oauthlib from 3.3.1 to 4.0.0 ([6c01a63](https://github.com/City-of-Helsinki/linkedevents/commit/6c01a63e594b5267f2167e2fb199e8c1bc1138b2))
* Bump pyjwt from 2.13.0 to 2.15.0 ([d1098fd](https://github.com/City-of-Helsinki/linkedevents/commit/d1098fd6ebf19f1d235891d59a9e62e9f39c3bc2))
* Bump social-auth-core from 4.9.1 to 5.0.0 ([4c825ec](https://github.com/City-of-Helsinki/linkedevents/commit/4c825ec98b435a5dcda2ce8ebc5148ec0b4b5073))
* Bump urllib3 from 2.7.0 to 2.8.0 ([0addb15](https://github.com/City-of-Helsinki/linkedevents/commit/0addb1503672913d3f11af000aa953294e1f85f6))
* Bump werkzeug from 3.1.8 to 3.1.9 ([6bf7f1a](https://github.com/City-of-Helsinki/linkedevents/commit/6bf7f1af8ac814f3f6c8343ce8ee68445043feaf))
* Upgrade django-helusers and replace python-jose with PyJWT ([dea7379](https://github.com/City-of-Helsinki/linkedevents/commit/dea7379b4ac135847f8cc869bb343e4438d72834))
* Upgrade resilient logger and normalize audit request IDs ([d7f2040](https://github.com/City-of-Helsinki/linkedevents/commit/d7f2040699fe46ce81dcb059ba7e01287150b753))

## [3.31.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.31.0...linkedevents-v3.31.1) (2026-09-22)


### Dependencies

* Bump soupsieve from 2.8.4 to 2.9 ([f03b6b4](https://github.com/City-of-Helsinki/linkedevents/commit/f03b6b4dd6b5f052d98e98165c3e4b32f68ff427))

## [3.31.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.30.1...linkedevents-v3.31.0) (2026-09-21)


### Features

* Allow setting User-Agent for outbound HTTP requests ([963ce38](https://github.com/City-of-Helsinki/linkedevents/commit/963ce38122c69d43eac8841156dbe9ae61878a13))


### Bug Fixes

* Registration notification subject changes for en and sv ([764e071](https://github.com/City-of-Helsinki/linkedevents/commit/764e071340753586616ab1c52b6330a7d981a483))
* Registrations notification subject Tervetuloa -&gt; Hei ([105292f](https://github.com/City-of-Helsinki/linkedevents/commit/105292f58ffd9d1b779a25f83806035661f64142))

## [3.30.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.30.0...linkedevents-v3.30.1) (2026-09-10)


### Bug Fixes

* Use new publisher for Enkora courses ([f321ca8](https://github.com/City-of-Helsinki/linkedevents/commit/f321ca8fb69bd99d5eaadc160b32f92128f601f4))

## [3.30.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.6...linkedevents-v3.30.0) (2026-09-07)


### Features

* Mark search endpoint as deprecated ([4734ce2](https://github.com/City-of-Helsinki/linkedevents/commit/4734ce24c84fedee6e7c207410566d8c09e09384))

## [3.29.6](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.5...linkedevents-v3.29.6) (2026-09-04)


### Dependencies

* Bump djangorestframework from 3.17.1 to 3.17.2 ([67477bf](https://github.com/City-of-Helsinki/linkedevents/commit/67477bfdc2f9dfbb66aec46e73f07aaa5e61c8d5))
* Bump icalendar from 7.1.2 to 7.1.3 ([9a9d4f9](https://github.com/City-of-Helsinki/linkedevents/commit/9a9d4f9ff08aab8ad224618995eb4f3f810c0fcd))

## [3.29.5](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.4...linkedevents-v3.29.5) (2026-08-27)


### Bug Fixes

* Address Sonar python:S1172 unused parameters ([54b255d](https://github.com/City-of-Helsinki/linkedevents/commit/54b255dc05e7966823ad052f39797a47ccb0076f))
* Address Sonar S1186 empty method issues ([23416da](https://github.com/City-of-Helsinki/linkedevents/commit/23416da1f3c948b2a319d734c3f132a50f379806))
* Address Sonar S1192 duplicate literal issues ([e3ad141](https://github.com/City-of-Helsinki/linkedevents/commit/e3ad141c1ad3a9b6a28215f2bbc2ffe6ba45fb39))
* Address Sonar S5797 dead price-description branch ([ba1b5a8](https://github.com/City-of-Helsinki/linkedevents/commit/ba1b5a8895fccf7268fe101d0c0a1f474082fcff))
* Address Sonar S8512 redundant assignment issues ([d8c01e3](https://github.com/City-of-Helsinki/linkedevents/commit/d8c01e33cdc1ef3ad403b60a34740d850c969734))
* Avoid N+1 queries in payment required notifications ([fea803f](https://github.com/City-of-Helsinki/linkedevents/commit/fea803fa3470fe9008c8b83b8663ca3ee180ff8f))
* Ignore local VS Code and Copilot skills files ([a382052](https://github.com/City-of-Helsinki/linkedevents/commit/a382052a6810308b291690556844f02bbc533f1e))
* Improve exception logging clarity for Sonar maintainability ([991d420](https://github.com/City-of-Helsinki/linkedevents/commit/991d42070741f5d921179f773d0cb5ef44d565b8))
* Reduce Sonar python:S3776 quick-win command complexity ([1a6afb8](https://github.com/City-of-Helsinki/linkedevents/commit/1a6afb8354903d0f02f5b135a70de2f762b65e8d))
* Reference Organization directly in event model foreign keys ([cd46818](https://github.com/City-of-Helsinki/linkedevents/commit/cd46818939eaf1e12d006f5bf35e79c36a3e65af))
* Rename Enkora origin constants to satisfy Sonar S1845 ([a756101](https://github.com/City-of-Helsinki/linkedevents/commit/a756101d2012f700b26368c425beac32fe41ee0d))
* Resolve Sonar docker:S6570 quoted variable issue ([8ec475a](https://github.com/City-of-Helsinki/linkedevents/commit/8ec475a9d62a438e3603be05bc8535234abcfc23))
* Resolve Sonar python:S1066 conditional merges ([626adf9](https://github.com/City-of-Helsinki/linkedevents/commit/626adf96366cec47076e4d35217ee7c81abda680))
* Resolve Sonar python:S112 generic exception issue ([3f28a15](https://github.com/City-of-Helsinki/linkedevents/commit/3f28a15a80e61e0b69b01598786b37957844a8d5))
* Resolve Sonar python:S3457 string formatting issue ([7da179f](https://github.com/City-of-Helsinki/linkedevents/commit/7da179fee52a860283bcd6180199463d03ebefd7))
* Resolve Sonar python:S5799 implicit concatenation issue ([f7d207d](https://github.com/City-of-Helsinki/linkedevents/commit/f7d207dbaf19c6fd224055066e302bd1d7052b0b))
* Resolve Sonar python:S6035 regex character class issue ([6d749d0](https://github.com/City-of-Helsinki/linkedevents/commit/6d749d00d3616207c9d73655c4a79238a63e22f3))
* Resolve Sonar python:S8517 min max selection issue ([3d90909](https://github.com/City-of-Helsinki/linkedevents/commit/3d9090920a602bb88cc61babd5d2aad276bc6602))


### Performance Improvements

* Prefer generator expressions in any/all checks ([eb071c3](https://github.com/City-of-Helsinki/linkedevents/commit/eb071c30a506671a22db649d9db3e4fb46635caa))
* Replace map-lambda collection builds with comprehensions ([2952e64](https://github.com/City-of-Helsinki/linkedevents/commit/2952e643ddcb7bd0658c54852e2b09b622213d42))

## [3.29.4](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.3...linkedevents-v3.29.4) (2026-08-20)


### Bug Fixes

* Complete DateRange ordering ([1573ce9](https://github.com/City-of-Helsinki/linkedevents/commit/1573ce96435220bc1a442043d2bc4ae5de16a100))
* Correct API template and email markup ([3401cdd](https://github.com/City-of-Helsinki/linkedevents/commit/3401cdd38275d5003f24c04608234c8e11ea186f))
* Correct end date handling in DOCX exports ([7c6c3f2](https://github.com/City-of-Helsinki/linkedevents/commit/7c6c3f2fcb654bee38a922039260bca48cb03255))
* Correct importer reliability issues ([7dd2598](https://github.com/City-of-Helsinki/linkedevents/commit/7dd2598b36c0eead865ade93b56ed8c13c11c842))


### Performance Improvements

* Avoid unnecessary Haystack removals for draft events ([84cf81b](https://github.com/City-of-Helsinki/linkedevents/commit/84cf81b73ff8fc74f0d794b0f414f4d308e3f136))


### Dependencies

* Bump sqlparse from 0.5.5 to 0.6.0 ([b085c64](https://github.com/City-of-Helsinki/linkedevents/commit/b085c64bb6135b6af96b4f33926d4c859c038609))

## [3.29.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.2...linkedevents-v3.29.3) (2026-08-14)


### Dependencies

* Bump django to latest 5.2.17 ([57d9ce0](https://github.com/City-of-Helsinki/linkedevents/commit/57d9ce049e079c521c1134a4bd8c9c258991218b))

## [3.29.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.1...linkedevents-v3.29.2) (2026-08-13)


### Bug Fixes

* **release-please:** Update uv.lock TOML JSONPath ([ef2c087](https://github.com/City-of-Helsinki/linkedevents/commit/ef2c087a3351e7e6bc37bd85d174b54767daa187))
* Validate image URL max length before hitting the database ([8f8206b](https://github.com/City-of-Helsinki/linkedevents/commit/8f8206b04203bcf35a1e57898fac21e543c6fabb))


### Performance Improvements

* **events:** Optimize indexing for multi-event create and update ([b32a744](https://github.com/City-of-Helsinki/linkedevents/commit/b32a7449542223bf87ad34333fcd7e060688f6a4))


### Dependencies

* Bump cryptography from 48.0.1 to 50.0.0 ([febb391](https://github.com/City-of-Helsinki/linkedevents/commit/febb391f2d7a0aad09060d7faae9bc9667ba491f))
* Bump django from 5.2.15 to 5.2.16 ([b795920](https://github.com/City-of-Helsinki/linkedevents/commit/b7959201f8a1d3b557dcff6b5c6e091792ea2e6c))
* Bump pillow from 12.2.0 to 12.3.0 ([2fa0438](https://github.com/City-of-Helsinki/linkedevents/commit/2fa043889aaf0d11d989db2fdec7403974c90475))
* Bump pyasn1 from 0.6.3 to 0.6.4 ([93f1d62](https://github.com/City-of-Helsinki/linkedevents/commit/93f1d621c7782b59d31c890916a44b384d5759d7))
* Bump setuptools from 82.0.1 to 83.0.0 ([a3565ed](https://github.com/City-of-Helsinki/linkedevents/commit/a3565ed215be4e505b725d5edf9f8b7d5e3137d2))
* Remove exclude newer from  HKI packages ([c44d52b](https://github.com/City-of-Helsinki/linkedevents/commit/c44d52b973e0d9bf195db2b6a171f831e465209d))
* Update django-orghierarchy for CSP compatibility ([1ff229d](https://github.com/City-of-Helsinki/linkedevents/commit/1ff229da6c6de1d04aa663273352ab3b2f038d16))

## [3.29.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.29.0...linkedevents-v3.29.1) (2026-06-22)


### Bug Fixes

* **audit_log:** Fix test failures after django-resilient-logger 2.3 ([0f05a17](https://github.com/City-of-Helsinki/linkedevents/commit/0f05a172e866d09374d23a09c214f2f0afdb0df6))
* **docker-compose:** Use standard Debian-based tag for postgis-image ([507cb8b](https://github.com/City-of-Helsinki/linkedevents/commit/507cb8bb7cb6eef747281c64652974b95b1059e1))
* **migrations:** Add events migration for the Keyword name indexes ([aa29504](https://github.com/City-of-Helsinki/linkedevents/commit/aa29504bda6fdb9196db9bc3daf917c5095fb5a7))


### Dependencies

* Bump cryptography from 48.0.0 to 48.0.1 ([3b3eed0](https://github.com/City-of-Helsinki/linkedevents/commit/3b3eed020ea6ef199f84f29b798c31275f5ed644))
* Update pre-commit tool versions ([4d5c1b3](https://github.com/City-of-Helsinki/linkedevents/commit/4d5c1b38ac3ace5dd8ba37203171f6cfb49851a1))


### Documentation

* Update Voikko linking instructions for macOS with uv ([e0ffc57](https://github.com/City-of-Helsinki/linkedevents/commit/e0ffc579f8a6fa64f15959da2b6c2d805395e4ae))

## [3.29.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.28.0...linkedevents-v3.29.0) (2026-06-12)


### Features

* Add management command to delete inactive users ([a91ec89](https://github.com/City-of-Helsinki/linkedevents/commit/a91ec89d1bd18bc143a5ac647d24f3c209be92eb))
* **csp:** Add [SELF] as default ([0ebb7b2](https://github.com/City-of-Helsinki/linkedevents/commit/0ebb7b2c7a66c4c9079d8e3577cb3a5122033bcb))
* **csp:** Add env configurable form-action ([0fe1207](https://github.com/City-of-Helsinki/linkedevents/commit/0fe1207913a0228f0c57347e570c780365bd4f0e))

## [3.28.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.27.1...linkedevents-v3.28.0) (2026-06-03)


### Features

* Add django-csp ([8605393](https://github.com/City-of-Helsinki/linkedevents/commit/8605393e2ffcb5d23200575808dbfe5f86b62c76))
* Add support for changing paid registrations to free ([5fa5421](https://github.com/City-of-Helsinki/linkedevents/commit/5fa5421015bd2956a1c03937af6cb5d7e9884df9))
* Retain sign up price groups on paid to free transition ([6b1f21d](https://github.com/City-of-Helsinki/linkedevents/commit/6b1f21dba0d9284a631dbceea8766b19b8fd940e))


### Bug Fixes

* Apply CodeRabbit auto-fixes ([23e643b](https://github.com/City-of-Helsinki/linkedevents/commit/23e643b4deed512985da9423b5071924d39ed53a))


### Performance Improvements

* **espoo-import:** Use EXISTS subquery instead of JOIN+DISTINCT ([02389bf](https://github.com/City-of-Helsinki/linkedevents/commit/02389bf6c0699db6c8e156268c1c55c207ec021d))
* New index of Events ([ecb7f6e](https://github.com/City-of-Helsinki/linkedevents/commit/ecb7f6e1e70f705d298289d9a141b0157f43b6f7))
* Prefetch offer_price_groups ([cb71a74](https://github.com/City-of-Helsinki/linkedevents/commit/cb71a742e7c215380c5bb3bf4bdad8ba3b228e3f))


### Dependencies

* Bump idna from 3.10 to 3.15 ([16f1e1d](https://github.com/City-of-Helsinki/linkedevents/commit/16f1e1d04ae4dee1b78d2aa751e4d0dec2465642))
* Bump urllib3 from 2.6.3 to 2.7.0 ([c93eb3f](https://github.com/City-of-Helsinki/linkedevents/commit/c93eb3f487779a191ead46f76d1800d23b8dd2f5))

## [3.27.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.27.0...linkedevents-v3.27.1) (2026-05-19)


### Dependencies

* Bump authlib from 1.6.11 to 1.6.12 ([ee02fa8](https://github.com/City-of-Helsinki/linkedevents/commit/ee02fa82bc016a48d7dce9c6e2841fc2b6d8b560))

## [3.27.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.26.3...linkedevents-v3.27.0) (2026-05-11)


### Features

* Use last_api_use-timestamp in permission deletions ([b4064ff](https://github.com/City-of-Helsinki/linkedevents/commit/b4064ffd755a45def39eb1376332b3798c3cd667))


### Dependencies

* Bump django from 5.2.13 to 5.2.14 ([6715080](https://github.com/City-of-Helsinki/linkedevents/commit/6715080d01cdb0bc1983b48aebbe2753dba4eea1))
* Bump pip from 26.0 to 26.1 ([e306921](https://github.com/City-of-Helsinki/linkedevents/commit/e3069212f1b28a29b7bdff670322645df38c9133))

## [3.26.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.26.2...linkedevents-v3.26.3) (2026-04-22)


### Bug Fixes

* **espoo-import:** Prevent deletion of objects still in DB ([b541f86](https://github.com/City-of-Helsinki/linkedevents/commit/b541f86b08b5b3678bbdea250d654ef6cac99350))


### Performance Improvements

* Optimize filter_division ([e4914e7](https://github.com/City-of-Helsinki/linkedevents/commit/e4914e787c86cafd4a98d27bb7d12f0859dfa0b8))


### Dependencies

* Bump lxml from 6.0.2 to 6.1.0 ([bc0fd60](https://github.com/City-of-Helsinki/linkedevents/commit/bc0fd60d3375dea6061289ee767ec7519c7c90c6))

## [3.26.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.26.1...linkedevents-v3.26.2) (2026-04-17)


### Bug Fixes

* **espoo-import:** Preserve related images referenced by old events ([3f19306](https://github.com/City-of-Helsinki/linkedevents/commit/3f19306e928d43a5e2dd69247bd9262cab63d4d5))
* **espoo-import:** Use keyword-syncher instead of place-syncher ([9af4a1a](https://github.com/City-of-Helsinki/linkedevents/commit/9af4a1a9c5170bd88b1d18a1539a0665bfdbe354))


### Dependencies

* Bump authlib from 1.6.9 to 1.6.11 ([28a6fbf](https://github.com/City-of-Helsinki/linkedevents/commit/28a6fbf1cabbf0ff0d6763a9703623b6c69207b2))

## [3.26.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.26.0...linkedevents-v3.26.1) (2026-04-14)


### Dependencies

* Bump cryptography from 46.0.6 to 46.0.7 ([15275c3](https://github.com/City-of-Helsinki/linkedevents/commit/15275c374dd4ac0ce7970b722d7724dd7d0b1c79))
* Bump django from 5.2.12 to 5.2.13 ([d778920](https://github.com/City-of-Helsinki/linkedevents/commit/d778920410648b248aeb6092cdd41f52cb4d8a55))
* Bump pillow from 12.1.1 to 12.2.0 ([eb9b395](https://github.com/City-of-Helsinki/linkedevents/commit/eb9b395a985583e171598088211fe78c4082dc32))
* Bump pytest from 9.0.1 to 9.0.3 ([6f5a317](https://github.com/City-of-Helsinki/linkedevents/commit/6f5a317231ec5d72517c1e1370f86f5d8f564b5c))

## [3.26.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.25.1...linkedevents-v3.26.0) (2026-04-01)


### Features

* Use django-helsinki-health-endpoints for readiness and healthz ([b2d488b](https://github.com/City-of-Helsinki/linkedevents/commit/b2d488b5f12ba02db07733fe365ee71e566c4c62))


### Dependencies

* Bump cryptography from 46.0.5 to 46.0.6 ([0139853](https://github.com/City-of-Helsinki/linkedevents/commit/01398530b4e19c1f82e74267db347006d1ef9243))
* Bump pyasn1, elasticsearch, urllib3 and sqlparse ([d9bd108](https://github.com/City-of-Helsinki/linkedevents/commit/d9bd108a3fbd103f5222c38f5ae351f7f8e1da62))
* Bump requests from 2.32.5 to 2.33.0 ([801ec41](https://github.com/City-of-Helsinki/linkedevents/commit/801ec41de652a854ff0e04139fc08b04970ffaa7))

## [3.25.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.25.0...linkedevents-v3.25.1) (2026-03-17)


### Bug Fixes

* **api-docs:** Fix legacy url redirects in production ([fa883a8](https://github.com/City-of-Helsinki/linkedevents/commit/fa883a8aae0dd5680597dd3465d201c5e17ee7ee))


### Dependencies

* Bump authlib from 1.6.7 to 1.6.9 ([05deb04](https://github.com/City-of-Helsinki/linkedevents/commit/05deb049939af1ee74c66e72ec5861ae8a3cef8b))
* Bump pyjwt from 2.10.1 to 2.12.0 ([efa78d0](https://github.com/City-of-Helsinki/linkedevents/commit/efa78d0608f7cce2c90acfc9d3a24ebed3a30046))

## [3.25.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.24.0...linkedevents-v3.25.0) (2026-03-12)


### Features

* Add new SignUp attendee status for awaiting payment ([db9187b](https://github.com/City-of-Helsinki/linkedevents/commit/db9187bb697bcb2ef31f267c9062967c7838767f))
* Disable django admin password login ([1f73b4d](https://github.com/City-of-Helsinki/linkedevents/commit/1f73b4d3ab87a835fa02794aa20849d2107472bd))
* **events:** Prefetch image related fields in event API ([666c896](https://github.com/City-of-Helsinki/linkedevents/commit/666c89675daa85b2c87c367480e7c87bfab1a589))
* Set attendee status "awaiting payment" for existing SignUps ([d0dfdd5](https://github.com/City-of-Helsinki/linkedevents/commit/d0dfdd5db26a9cce60c44ba860ebea1b2cc7a003))
* Support full-text search for multiple languages ([d4a6d65](https://github.com/City-of-Helsinki/linkedevents/commit/d4a6d65bd6ebfa51d9cbb56f27d8bac0630f67a8))


### Dependencies

* Bump authlib from 1.6.6 to 1.6.7 ([63af80b](https://github.com/City-of-Helsinki/linkedevents/commit/63af80becd8dd84cb7bf134b362c3089dbae3b9b))
* Bump django from 5.2.11 to 5.2.12 ([38af17b](https://github.com/City-of-Helsinki/linkedevents/commit/38af17b7956a05220ef771c98a6ab8362a777ab6))
* Bump werkzeug from 3.1.5 to 3.1.6 ([6fe8e2b](https://github.com/City-of-Helsinki/linkedevents/commit/6fe8e2b3923f1e7629f54350ca668e153884cbed))


### Documentation

* Add documentation for full_text search filters ([f1379c6](https://github.com/City-of-Helsinki/linkedevents/commit/f1379c68da00b09a58c39acdc72cf2001070880e))
* Update api docs ([272f443](https://github.com/City-of-Helsinki/linkedevents/commit/272f4431a1929a357be1490ab4a8c78a0f4499b7))

## [3.24.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.23.4...linkedevents-v3.24.0) (2026-02-18)


### Features

* Check signups exists when updating with SignUpGroupSerializer ([0f44886](https://github.com/City-of-Helsinki/linkedevents/commit/0f44886abb1ab43a2fed24c89b25998fd6d25a16))
* List personally identifiable information separately for sentry ([4d5bd39](https://github.com/City-of-Helsinki/linkedevents/commit/4d5bd3968d756a772ac230d0e620b9a079282ed0))
* Remove old AuditLogEntry model ([eca95ea](https://github.com/City-of-Helsinki/linkedevents/commit/eca95ea252f331d7240ad824b09bd4a80d9e1676))

## [3.23.4](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.23.3...linkedevents-v3.23.4) (2026-02-12)


### Dependencies

* Bump pillow from 11.3.0 to 12.1.1 ([85af7de](https://github.com/City-of-Helsinki/linkedevents/commit/85af7de288e825340dca37bd1d55232e9cdd91b3))

## [3.23.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.23.2...linkedevents-v3.23.3) (2026-02-11)


### Dependencies

* Bump cryptography from 46.0.1 to 46.0.5 ([14d2ef8](https://github.com/City-of-Helsinki/linkedevents/commit/14d2ef8080cf3633c9d615618bc245b8955f7ca9))

## [3.23.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.23.1...linkedevents-v3.23.2) (2026-02-05)


### Dependencies

* Bump django from 5.2.9 to 5.2.11 ([b54c2b3](https://github.com/City-of-Helsinki/linkedevents/commit/b54c2b36593914a956e1ca74409ddc087b9cf357))
* Bump pip from 25.3 to 26.0 ([d9eafe5](https://github.com/City-of-Helsinki/linkedevents/commit/d9eafe5675a0cd6c20c98b461734f87f8e6c9159))

## [3.23.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.23.0...linkedevents-v3.23.1) (2026-01-28)


### Dependencies

* Bump wheel from 0.45.1 to 0.46.2 ([7f0272d](https://github.com/City-of-Helsinki/linkedevents/commit/7f0272d4153660639397533a01075b704cafc07b))

## [3.23.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.22.1...linkedevents-v3.23.0) (2026-01-19)


### Features

* Add support for notifying event division financial admins ([94265d7](https://github.com/City-of-Helsinki/linkedevents/commit/94265d784f1be9e29a824b89ea61c8126dc14a4c))


### Bug Fixes

* Handle missing location name in docx filename ([2bedbf5](https://github.com/City-of-Helsinki/linkedevents/commit/2bedbf5216b475b2be99c875eb6e428257cfd55d))

## [3.22.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.22.0...linkedevents-v3.22.1) (2026-01-13)


### Dependencies

* Bump authlib from 1.6.5 to 1.6.6 ([2af2649](https://github.com/City-of-Helsinki/linkedevents/commit/2af26495f3c306d8dbbf1739e0e613d6553b4b53))
* Bump werkzeug from 3.1.4 to 3.1.5 ([da99d23](https://github.com/City-of-Helsinki/linkedevents/commit/da99d2309f81e6a795dd1c071255a1cb1b3064dc))

## [3.22.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.21.0...linkedevents-v3.22.0) (2026-01-08)


### Features

* Notify financial admin on paid registration creation ([9b736b0](https://github.com/City-of-Helsinki/linkedevents/commit/9b736b08e90805e0e46069798b6cf8560ce73f4f))
* Use django-resilient-logger for audit logging ([03872ff](https://github.com/City-of-Helsinki/linkedevents/commit/03872ffa1f9c6be0017d9b6e51de33c411f8afe8))


### Bug Fixes

* Notification url link ([45901a3](https://github.com/City-of-Helsinki/linkedevents/commit/45901a31d540465bc06523358962e162470a324c))
* Refactor pipelines ([#1139](https://github.com/City-of-Helsinki/linkedevents/issues/1139)) ([e915431](https://github.com/City-of-Helsinki/linkedevents/commit/e91543194cf5534de6821a480247039f9c39dd54))


### Reverts

* Allow financial admins to create and edit merchants and accounts ([49c082e](https://github.com/City-of-Helsinki/linkedevents/commit/49c082e1c4cc40f0ed0e3072a3c1321b1dd01280))

## [3.21.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.20.0...linkedevents-v3.21.0) (2025-12-17)


### Features

* Add settings.SKIP_PROXY_URLS ([560210b](https://github.com/City-of-Helsinki/linkedevents/commit/560210b52df930c4e2cb01961cac314e325f21a5))
* Proxy image url ([0dcc96d](https://github.com/City-of-Helsinki/linkedevents/commit/0dcc96d86014ccec63ade8fb99f1dca24fd7109a))


### Bug Fixes

* Allow financial admins to create and edit merchants and accounts ([7ec8488](https://github.com/City-of-Helsinki/linkedevents/commit/7ec8488f6d5cd18ca5cc3e69608e2adebb8010d6))
* Put event list instead of dict is bad request ([2da2b17](https://github.com/City-of-Helsinki/linkedevents/commit/2da2b17449959fa16453374d92571cca1d35185e))

## [3.20.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.19.0...linkedevents-v3.20.0) (2025-12-12)


### Features

* Allow dynamic sentry trace ignore paths ([9460829](https://github.com/City-of-Helsinki/linkedevents/commit/9460829dd0445cba1a9197eee9ef378ffdc902f2))
* Allow Sentry uWSGI-plugin to be optional ([51875a1](https://github.com/City-of-Helsinki/linkedevents/commit/51875a162bc19c93be885ea2e785469cb7c8922d))


### Bug Fixes

* Prevent editing web store account fields via registration view ([6dc7a5b](https://github.com/City-of-Helsinki/linkedevents/commit/6dc7a5bcbcf533f9701035c67c99c278515048bb))

## [3.19.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.18.1...linkedevents-v3.19.0) (2025-12-09)


### Features

* Add 13,5% vat percentage ([f64efa0](https://github.com/City-of-Helsinki/linkedevents/commit/f64efa0453b1da0f0362248657a0c7f662da7e88))
* Change logging format to json ([e01dc8b](https://github.com/City-of-Helsinki/linkedevents/commit/e01dc8b143546f15fa074455210d3651a400c2aa))
* Remove x-prefixes from fulltext search ([389dd3e](https://github.com/City-of-Helsinki/linkedevents/commit/389dd3e8e21caac0bd87ece1884c667179c643a9))


### Dependencies

* Bump django from 5.2.8 to 5.2.9 ([1a6ded3](https://github.com/City-of-Helsinki/linkedevents/commit/1a6ded3878498963241103240d49a401a7697bb7))
* Bump pip from 25.2 to 25.3 ([bbe6dfd](https://github.com/City-of-Helsinki/linkedevents/commit/bbe6dfd7587e63d577ee9b32209b640f0ea50e4c))
* Bump werkzeug from 3.1.3 to 3.1.4 ([6736588](https://github.com/City-of-Helsinki/linkedevents/commit/6736588db693f8723eb52f98be909685fc7f8e7a))
* Move uwsgi and uwsgitop to main requirements ([5e45937](https://github.com/City-of-Helsinki/linkedevents/commit/5e45937ebe100bfb0acd93ca5ddf7cf6092f9c7e))

## [3.18.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.18.0...linkedevents-v3.18.1) (2025-11-10)


### Dependencies

* Bump django from 5.2.7 to 5.2.8 ([29f52fb](https://github.com/City-of-Helsinki/linkedevents/commit/29f52fba62db1e21de580d4eef81e223ad0f19e7))

## [3.18.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.17.3...linkedevents-v3.18.0) (2025-11-07)


### Features

* Add WEB_STORE_REFUND_DEADLINE_DAYS ([d2fb024](https://github.com/City-of-Helsinki/linkedevents/commit/d2fb0240fb81d1ffc2fe00839c3e15b7f254fd33))

## [3.17.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.17.2...linkedevents-v3.17.3) (2025-10-22)


### Bug Fixes

* Use signup_group contact person for payment notification ([d12094b](https://github.com/City-of-Helsinki/linkedevents/commit/d12094b8cf91ced8dfb3ebdeec388e4ffdd167b8))

## [3.17.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.17.1...linkedevents-v3.17.2) (2025-10-13)


### Dependencies

* Bump authlib from 1.6.4 to 1.6.5 ([c5ab056](https://github.com/City-of-Helsinki/linkedevents/commit/c5ab05607e308ac95dfdac1fc0cb822e0e52378e))
* Bump django from 5.2.6 to 5.2.7 ([96cd28c](https://github.com/City-of-Helsinki/linkedevents/commit/96cd28c7c2397db67c860f093f90fdb680ef69f1))
* Bump social-auth-app-django from 5.5.1 to 5.6.0 ([3012e6a](https://github.com/City-of-Helsinki/linkedevents/commit/3012e6a3392c45d7f9f034d1e0805c4239502e3e))

## [3.17.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.17.0...linkedevents-v3.17.1) (2025-09-29)


### Dependencies

* Update packages ([5b3dd21](https://github.com/City-of-Helsinki/linkedevents/commit/5b3dd21b2dace3f0918b952039271e0a07ddc227))

## [3.17.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.16.1...linkedevents-v3.17.0) (2025-09-23)


### Features

* Audit log only authenticated requests ([aa6740d](https://github.com/City-of-Helsinki/linkedevents/commit/aa6740da57175a1393bc77bc0e202936a12be455))


### Dependencies

* Bump authlib from 1.6.3 to 1.6.4 ([dc4ec4a](https://github.com/City-of-Helsinki/linkedevents/commit/dc4ec4a087eaeb0d1992185a1924689d6b007cfb))

## [3.16.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.16.0...linkedevents-v3.16.1) (2025-09-18)


### Bug Fixes

* Import Mapping from collections.abc instead of collections ([dcf4151](https://github.com/City-of-Helsinki/linkedevents/commit/dcf415192113a5b5750740a1259c1c8ff28b1f0a))

## [3.16.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.15.4...linkedevents-v3.16.0) (2025-09-16)


### Features

* Switch to Python 3.12 ([82ce13d](https://github.com/City-of-Helsinki/linkedevents/commit/82ce13d683da1c46379df4994f36522ae6bcbed0))
* Update full text sorting ([d06d59c](https://github.com/City-of-Helsinki/linkedevents/commit/d06d59c7a65b9abdc357a1fb350d5c904b420ae8))


### Bug Fixes

* Add helusers last_api_use migration ([4ace0b5](https://github.com/City-of-Helsinki/linkedevents/commit/4ace0b5d61eb1f76331953f8a21eb583f24ee433))
* Hide_recurring_children_sub_events performance ([9c7a1d1](https://github.com/City-of-Helsinki/linkedevents/commit/9c7a1d157831a0926f53e08f481067f9a52b081c))
* Migrate from PickleSerializer to TunnistamoOIDCSerializer ([f1f6cf9](https://github.com/City-of-Helsinki/linkedevents/commit/f1f6cf9e2b1726f7e00e687545b154d5e9af4d92))
* Re-generate conflicting migration ([274d971](https://github.com/City-of-Helsinki/linkedevents/commit/274d971b39614788a2529b62d556d2d9ab4314fb))
* Remove required from data_source in schema generation ([27df7b6](https://github.com/City-of-Helsinki/linkedevents/commit/27df7b66547aa8d063db640427c8d2a596f48a7a))


### Performance Improvements

* Add PostgreSQL index recommendations ([b5585f5](https://github.com/City-of-Helsinki/linkedevents/commit/b5585f51e9226da62165f0b0c3973258a4d65acd))


### Dependencies

* Bump to django 5.2 and upgrade requirements ([f2e0e25](https://github.com/City-of-Helsinki/linkedevents/commit/f2e0e252b67628060f3804d4a542d7b6e4ad3d11))

## [3.15.4](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.15.3...linkedevents-v3.15.4) (2025-09-10)


### Performance Improvements

* Add maxsize to fulltext words cache ([5ec0722](https://github.com/City-of-Helsinki/linkedevents/commit/5ec07221cd100e64c2531075914e9b6bfb0699f0))


### Dependencies

* Bump django from 4.2.23 to 4.2.24 ([5eb1ad4](https://github.com/City-of-Helsinki/linkedevents/commit/5eb1ad473b50081ee2e064deb7adbd6b4d0114eb))

## [3.15.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.15.2...linkedevents-v3.15.3) (2025-09-03)


### Bug Fixes

* Unstable result order from voikko analyze ([2ef39e6](https://github.com/City-of-Helsinki/linkedevents/commit/2ef39e6b3dc6bcdaebd619729854b7a6bbb1c1e1))
* Use plain lists in fulltext search vectors ([43c1cd4](https://github.com/City-of-Helsinki/linkedevents/commit/43c1cd47f3418dd956a8da00cb00a9bd4ea5f69e))


### Performance Improvements

* Cache get_word_bases-function results ([e677e17](https://github.com/City-of-Helsinki/linkedevents/commit/e677e1791949ae6a53f8433182940ad66fa84ecd))


### Dependencies

* Bump pip-tools ([dc64d3f](https://github.com/City-of-Helsinki/linkedevents/commit/dc64d3f9407b486b3fcfb580e15176ce95a82e13))
* Bump postgresql to 17 ([1b0e9a1](https://github.com/City-of-Helsinki/linkedevents/commit/1b0e9a1c74c4504108ef29275f5ffc2f966e9624))
* Bump psycopg ([7865a09](https://github.com/City-of-Helsinki/linkedevents/commit/7865a09ffaa88894c1c8ab8b7e191ec3ad855bf9))

## [3.15.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.15.1...linkedevents-v3.15.2) (2025-08-18)


### Bug Fixes

* **registration:** Lock the registration when creating signups ([e38f714](https://github.com/City-of-Helsinki/linkedevents/commit/e38f7148d6c484d5057cc96ec71007439d7e2470))

## [3.15.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.15.0...linkedevents-v3.15.1) (2025-08-18)


### Bug Fixes

* Add missing data_sources to _optimize_include ([e746bae](https://github.com/City-of-Helsinki/linkedevents/commit/e746baed59e3794055c7e5f184bd0149c4fe0fa1))

## [3.15.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.14.2...linkedevents-v3.15.0) (2025-08-13)


### Features

* **events:** Add filter field order validation ([c186a10](https://github.com/City-of-Helsinki/linkedevents/commit/c186a102b54e97c7729b5aba7542364263141900))
* **events:** Add space separator to html tags ([f38f423](https://github.com/City-of-Helsinki/linkedevents/commit/f38f423274837ece5a19f71a56de01fcce4d735f))
* **events:** Add sub_events filter to be paired with hide_recurring ([171a47c](https://github.com/City-of-Helsinki/linkedevents/commit/171a47c97e080cb7381a2071a11129c2ae4a4fb2))
* **events:** Apply EventFilter filters last ([ad6eabf](https://github.com/City-of-Helsinki/linkedevents/commit/ad6eabfc9f665afeb8f0b196494e76c32c10bda7))
* **sentry:** Exclude health check endpoints from tracing ([af00353](https://github.com/City-of-Helsinki/linkedevents/commit/af00353fef0a900b21ee2b69db92ed454e192e3b))


### Bug Fixes

* Add hashes to requirements ([aab8ad1](https://github.com/City-of-Helsinki/linkedevents/commit/aab8ad1543f3073e91666a8130870f4cc82eeff5))
* **enkora-importer:** Add place data for Kivikko ice hall ([88c24d4](https://github.com/City-of-Helsinki/linkedevents/commit/88c24d4ca68e11b3112c4b96113554650f349556))


### Dependencies

* Bump pillow from 11.2.1 to 11.3.0 ([a2b4d83](https://github.com/City-of-Helsinki/linkedevents/commit/a2b4d837d0638a0fde363bcce990fabb37d7bca9))

## [3.14.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.14.1...linkedevents-v3.14.2) (2025-06-12)


### Dependencies

* Bump django to 4.2.23 ([90b89aa](https://github.com/City-of-Helsinki/linkedevents/commit/90b89aaf9df70df9022b15b0f948a04603b63eb4))

## [3.14.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.14.0...linkedevents-v3.14.1) (2025-06-12)


### Dependencies

* Bump requests from 2.32.3 to 2.32.4 ([f98f5e2](https://github.com/City-of-Helsinki/linkedevents/commit/f98f5e2991582aa14f19ba13e6461abf20617b97))

## [3.14.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.13.1...linkedevents-v3.14.0) (2025-06-09)


### Features

* Add all supported languages to search ([675953e](https://github.com/City-of-Helsinki/linkedevents/commit/675953ea7412341fb295d37073b0ea46db60a488))
* Add event audience to search index ([30ed8a7](https://github.com/City-of-Helsinki/linkedevents/commit/30ed8a7fe0fb6240c71f3b06389dff03c0154abd))
* Add more Sentry configuration options ([74c9b0d](https://github.com/City-of-Helsinki/linkedevents/commit/74c9b0dee7dc92212966365f08397ace4eeffa22))
* Add support for Voikko stopword classes ([ab104da](https://github.com/City-of-Helsinki/linkedevents/commit/ab104da999e17b4fceb8b6704ca007f818d61045))
* Add time limit to event search index rebuild ([82c008f](https://github.com/City-of-Helsinki/linkedevents/commit/82c008f4ac17a6271a74ee62948a5146a059731e))
* Convert numbers to words for fi-index ([dd9cec8](https://github.com/City-of-Helsinki/linkedevents/commit/dd9cec845e72806aece405fc0e4c484cc2b895fe))
* Convert numbers to words in other languages ([984c3d2](https://github.com/City-of-Helsinki/linkedevents/commit/984c3d274fe55d086c1a8dcd7937d0a0130a8144))
* Delete EventSearchIndex in batches ([3088d48](https://github.com/City-of-Helsinki/linkedevents/commit/3088d48e52818206366c088b45fdca1008f86235))
* Enhance index creation input ([78fb391](https://github.com/City-of-Helsinki/linkedevents/commit/78fb39152fdec113b37716afc9d6444fb3f7828c))
* **events:** Command for adding kasko related keywords ([68bf0a1](https://github.com/City-of-Helsinki/linkedevents/commit/68bf0a167fab37353f5b7df9e9bae049359e03c8))
* Improve index special character handling ([97cbd54](https://github.com/City-of-Helsinki/linkedevents/commit/97cbd5416e803bdadeeccd8b604ee1a39910b4b8))
* Remove html tags and newlines from index ([0fa2b10](https://github.com/City-of-Helsinki/linkedevents/commit/0fa2b104d12a5ebe35c14d8133a7b073676557df))
* Replace non-word characters with space ([46b765f](https://github.com/City-of-Helsinki/linkedevents/commit/46b765f51f09a83322d07a416349bc5466235af9))
* Use weighted words fields ([a93483d](https://github.com/City-of-Helsinki/linkedevents/commit/a93483d1ab61fe63f6cc4f25bada790389752222))


### Bug Fixes

* Audit log production urls ([898e37d](https://github.com/City-of-Helsinki/linkedevents/commit/898e37d7e9018a188acadd42a704e678e4997a2e))
* **events:** Make EventSearchIndex modified times nullable ([1662bc2](https://github.com/City-of-Helsinki/linkedevents/commit/1662bc2b7dcc7e5ee8835d2161d08ea1895a0254))


### Dependencies

* Add num2words package ([b973528](https://github.com/City-of-Helsinki/linkedevents/commit/b9735289fd2a18f0538adc8ea7e1b6405fb503fc))
* Bump django from 4.2.20 to 4.2.21 ([5afdb4d](https://github.com/City-of-Helsinki/linkedevents/commit/5afdb4de51b18e282fa1e3939e968f6bc19810a8))
* Bump django from 4.2.21 to 4.2.22 ([219a059](https://github.com/City-of-Helsinki/linkedevents/commit/219a0594a86656f7581497ce94909f79dd10d8c3))

## [3.13.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.13.0...linkedevents-v3.13.1) (2025-04-16)


### Performance Improvements

* Rebuild event search index in batches ([302da48](https://github.com/City-of-Helsinki/linkedevents/commit/302da48627861c96e87823e46ef8606a4685f943))

## [3.13.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.12.0...linkedevents-v3.13.0) (2025-04-14)


### Features

* Add feature-flag for event search signals ([d3940dd](https://github.com/City-of-Helsinki/linkedevents/commit/d3940dd3d97b3e6f5f083b8635be7e08ff55e9b1))
* Auto-sync event search index on event save ([a09f96d](https://github.com/City-of-Helsinki/linkedevents/commit/a09f96d055c17d5b13c5af012e5bef059f23b86e))
* Cache Voikko analysis ([fcb8c3f](https://github.com/City-of-Helsinki/linkedevents/commit/fcb8c3f15fd7802abaa9c1a9ab49642b2ee606e4))
* Do a harakiri faster if every process has at least one waiting job ([9671a48](https://github.com/City-of-Helsinki/linkedevents/commit/9671a48c569fe7d4baa46bf0a6084da9c1aa3b51))
* **events:** Add filter param to hide super events ([595da7a](https://github.com/City-of-Helsinki/linkedevents/commit/595da7aa6ab6e5b4f6548c534aa482c41253e43b))
* **events:** Add weekday filter for events ([0259370](https://github.com/City-of-Helsinki/linkedevents/commit/02593706452f48a807deba1c747008a21a2e6835))
* **full-text-search:** Add support for clean ([14e826d](https://github.com/City-of-Helsinki/linkedevents/commit/14e826de08aaf8688a7c6ced6718ce6a2b2016bc))
* **full-text-search:** Replace ".,:;" with space ([4d817ef](https://github.com/City-of-Helsinki/linkedevents/commit/4d817ef6784e5cfbc3cfd9c7e644a970274111fe))
* **full-text-search:** Replace search model ([45623ce](https://github.com/City-of-Helsinki/linkedevents/commit/45623cec2b43a4287ffbb0ba58a3be8d303300f4))
* **full-text-search:** Update on delete-rules ([d0c7c55](https://github.com/City-of-Helsinki/linkedevents/commit/d0c7c55bc17efa3cdc7da47acc1851ddb99b69f4))
* **full-text-search:** Update search vector data ([8840646](https://github.com/City-of-Helsinki/linkedevents/commit/8840646638dfcb7e2cfb84ad748c96695a9941a0))
* **full-text-search:** Use explicit config path ([222b7a6](https://github.com/City-of-Helsinki/linkedevents/commit/222b7a65856df148fd63e47f5625a3bae471d253))
* **full-text-search:** Use morpho-dict in Voikko ([29df570](https://github.com/City-of-Helsinki/linkedevents/commit/29df570cb669988e3df653913963b7fdd27a3f65))
* Improve uwsgi options ([61d7e26](https://github.com/City-of-Helsinki/linkedevents/commit/61d7e26347bff22c12a79274b0a3204c42af9c01))
* Use simple search config ([fb6626a](https://github.com/City-of-Helsinki/linkedevents/commit/fb6626a675aa7e785eba54b378a54dc50d4bf58f))
* Use word bases instead of syllables ([6ca75d0](https://github.com/City-of-Helsinki/linkedevents/commit/6ca75d0db2535fa933181e4e9ef0f96b8b27284c))


### Bug Fixes

* Utilize GDAL/GEOS env variables in settings ([cf14b45](https://github.com/City-of-Helsinki/linkedevents/commit/cf14b457df57bcb2a054518407b5a3a1d6cb399c))


### Dependencies

* Add libvoikko and update requirements ([e356795](https://github.com/City-of-Helsinki/linkedevents/commit/e356795a1c90fd79f77a5ae258341cdbcc077b85))
* Bump uwsgi ([f2372c0](https://github.com/City-of-Helsinki/linkedevents/commit/f2372c0c8251314d057790c8b4f795ce731a90ef))


### Documentation

* **full-text-search:** Add Voikko instructions ([fe7c6c3](https://github.com/City-of-Helsinki/linkedevents/commit/fe7c6c39b42a96ef9f79d738788f7d7fbe808cce))

## [3.12.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.11.1...linkedevents-v3.12.0) (2025-03-25)


### Features

* **registration:** Add command for sending payment required with link ([f74b8be](https://github.com/City-of-Helsinki/linkedevents/commit/f74b8beca0e4fa35e037505ea5e7749523a91376))
* **registration:** Add expiry_notification_sent_at to SignUpPayment ([8da67d6](https://github.com/City-of-Helsinki/linkedevents/commit/8da67d614ad93b6af692a532fc02540740140361))
* **registration:** Do not send singup payment notification on creation ([562906d](https://github.com/City-of-Helsinki/linkedevents/commit/562906de9951155feb7a98394e034f933150bf00))


### Bug Fixes

* **events:** Prefetch images__data_source ([dbba01f](https://github.com/City-of-Helsinki/linkedevents/commit/dbba01ffe05c5e8a3049b4a8f9dd58073dac8e94))
* **events:** Prefetch images__license ([086d153](https://github.com/City-of-Helsinki/linkedevents/commit/086d1536ec76a8c966a6ecb192ad566828c8970e))

## [3.11.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.11.0...linkedevents-v3.11.1) (2025-03-07)


### Dependencies

* Bump cryptography from 43.0.1 to 44.0.1 ([7f840a5](https://github.com/City-of-Helsinki/linkedevents/commit/7f840a5ac4bd4e8b065020220ef7a680eaeea8b4))
* Bump django from 4.2.18 to 4.2.20 ([080658f](https://github.com/City-of-Helsinki/linkedevents/commit/080658fe3ebc1a51579af3140f3e7b8a7fdb8306))
* Bump jinja2 from 3.1.5 to 3.1.6 ([cfe16de](https://github.com/City-of-Helsinki/linkedevents/commit/cfe16de8e1a87e3372985651d527294d212afe70))

## [3.11.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.10.3...linkedevents-v3.11.0) (2025-03-05)


### Features

* **events:** Add image's license_url to api ([7128b94](https://github.com/City-of-Helsinki/linkedevents/commit/7128b94c64fc3a165e3d77938a7006a91e5f3507))

## [3.10.3](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.10.2...linkedevents-v3.10.3) (2025-02-17)


### Bug Fixes

* Lippupiste importer ([c78048f](https://github.com/City-of-Helsinki/linkedevents/commit/c78048f5a4270c56bf219e66d90b7da917296968))


### Documentation

* Improve Offer.is_free description ([75ea578](https://github.com/City-of-Helsinki/linkedevents/commit/75ea578a80546c976b0d4eed8d1e0adc7a36982f))

## [3.10.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.10.1...linkedevents-v3.10.2) (2025-02-04)


### Bug Fixes

* Add grace period to seat reservations expiration ([ea8ee57](https://github.com/City-of-Helsinki/linkedevents/commit/ea8ee57087ac0a8b58b39bb1373c0183e62a63ff))
* **registration:** Reapply allow customer groups with zero price ([9725673](https://github.com/City-of-Helsinki/linkedevents/commit/97256732cb546b0fd3fe4db11f319ab82cdbf938))


### Miscellaneous Chores

* Switch to City of Helsinki's ubi gdal image ([e2f504b](https://github.com/City-of-Helsinki/linkedevents/commit/e2f504b78d0f137abd59a714536e4c40ab558cab))

## [3.10.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.10.0...linkedevents-v3.10.1) (2025-01-15)


### Bug Fixes

* **events:** Use espoo api days back conf as int ([35abc25](https://github.com/City-of-Helsinki/linkedevents/commit/35abc251b3982a1d569643a4babe1ee5e4326e56))
* Gaierror when attempting to resolve unresolvable hostname in DEBUG ([189864c](https://github.com/City-of-Helsinki/linkedevents/commit/189864cfb90ec1a395f58feebe39b511eb9479f2))


### Dependencies

* Bump django to 4.2.18 ([3ca0b0a](https://github.com/City-of-Helsinki/linkedevents/commit/3ca0b0a3273dd7579cbb49a1295cfc35b2f3f46a))
* Bump jinja2 from 3.1.4 to 3.1.5 ([408ba97](https://github.com/City-of-Helsinki/linkedevents/commit/408ba97a63266203cdb4a381a7e05d161aedd6ba))

## [3.10.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.9.2...linkedevents-v3.10.0) (2025-01-08)


### Features

* **registrations:** Add ordering for registrations view ([36d8a0b](https://github.com/City-of-Helsinki/linkedevents/commit/36d8a0bffe78b8c7cec47b1b8c89527152ba27a9))
* Remove GDPR_DISABLE_API_DELETION setting ([4432550](https://github.com/City-of-Helsinki/linkedevents/commit/44325501e2468d783e2a837077fea5e92bd8103e))


### Bug Fixes

* Always update offer info_url when creating new registration ([6eef8ec](https://github.com/City-of-Helsinki/linkedevents/commit/6eef8ecc745918815f1f327cb45001d2b9656118))
* **registration:** Order signups by signup order in excel ([122d6cf](https://github.com/City-of-Helsinki/linkedevents/commit/122d6cf02d2308824c1e285c41fa686737fc3179))


### Reverts

* "fix(registrations): order signups in descending order" ([2f7abe8](https://github.com/City-of-Helsinki/linkedevents/commit/2f7abe85fcc279f7c17edff747228217bba3949e))

## [3.9.2](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.9.1...linkedevents-v3.9.2) (2024-12-11)


### Bug Fixes

* **registrations:** Order signups in descending order ([7b8c47f](https://github.com/City-of-Helsinki/linkedevents/commit/7b8c47ff5af05fcd2ca255f8e401ba83551d13ce))


### Dependencies

* Bump django from 4.2.16 to 4.2.17 ([ed18f6a](https://github.com/City-of-Helsinki/linkedevents/commit/ed18f6a7080bc9c3da30e439b1219ccc0a6e311c))

## [3.9.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.9.0...linkedevents-v3.9.1) (2024-11-05)


### Bug Fixes

* **events:** Use django qs functions in max_* and min_duration filters ([07b27b3](https://github.com/City-of-Helsinki/linkedevents/commit/07b27b38a2a1b31090b749efe2dbffdc19131c80))
* Use django's static root in swagger schema url config ([ea21c23](https://github.com/City-of-Helsinki/linkedevents/commit/ea21c231d76e3506b1b1a2af6c38e3bafc57215a))


### Dependencies

* Bump werkzeug from 3.0.4 to 3.0.6 ([c1f7909](https://github.com/City-of-Helsinki/linkedevents/commit/c1f7909e4b28f7ee3098dc2672d8b5e55fcafc18))

## [3.9.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.8.0...linkedevents-v3.9.0) (2024-10-10)


### Features

* **gdpr-api:** In deletion check for upcoming signups ([50b4e48](https://github.com/City-of-Helsinki/linkedevents/commit/50b4e4802218da13578895dd7a4ab3588608a370))
* **gdpr-api:** Prevent deletion when payments ongoing ([ac27878](https://github.com/City-of-Helsinki/linkedevents/commit/ac27878fb4de1280ff5316e8073f7ba6b6834c1e))


### Bug Fixes

* **registration:** Order signups by id ([3058608](https://github.com/City-of-Helsinki/linkedevents/commit/3058608d9c7a14bb394a7221ea5725dfeabef057))
* Remove matko importer ([4efdee9](https://github.com/City-of-Helsinki/linkedevents/commit/4efdee928eb3e29612b030455277cda6214aa432))

## [3.8.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.7.1...linkedevents-v3.8.0) (2024-09-25)


### Features

* **espoo-importer:** Restrict importing old espoo events ([5b6364d](https://github.com/City-of-Helsinki/linkedevents/commit/5b6364d357803c009fbf3410d2da72529bfadd0b))
* **events:** Add has_user_editable_resources to API ([d802de2](https://github.com/City-of-Helsinki/linkedevents/commit/d802de2ebabefd37f2358df945dd29378d06ca0c))
* **events:** Only superusers can edit org users ([eae9327](https://github.com/City-of-Helsinki/linkedevents/commit/eae9327a97bfc2e8fded58a884f850d25cd53c7d))
* **events:** Use noreply address for feedback ([40cdd77](https://github.com/City-of-Helsinki/linkedevents/commit/40cdd773132e0cd73d17f28b4f0a5a760ea7981f))
* **registration:** Add lang attr to email base template ([6bc7b3c](https://github.com/City-of-Helsinki/linkedevents/commit/6bc7b3c9baae0d8fcce5e4fc88583356e853a6ff))
* **registration:** Add title elem to email templates ([77c488e](https://github.com/City-of-Helsinki/linkedevents/commit/77c488ec6b130207d1d109845cff2a102cfb8d8e))
* **registration:** Authentication for web store webhooks ([f53ddf6](https://github.com/City-of-Helsinki/linkedevents/commit/f53ddf6e1c568c46aa81f9c17d220944ad1df9c1))
* **registration:** Check refund status from a new endpoint ([77000ed](https://github.com/City-of-Helsinki/linkedevents/commit/77000ed33cab1c97566f5a0bf0a416dde345659a))
* **registration:** Only admins can delete signup after event start_time ([9d2cdcd](https://github.com/City-of-Helsinki/linkedevents/commit/9d2cdcd39e87eb343b32422f9abeba74fc558b4b))
* **registration:** Order XLSX primarily by attendee_status ([bc345aa](https://github.com/City-of-Helsinki/linkedevents/commit/bc345aa9878245f89862d787771f5c1aa95a93c8))
* **registration:** Replace general VAT percentage with 25,5 ([73a4cf8](https://github.com/City-of-Helsinki/linkedevents/commit/73a4cf87a7f183f8b6bcbbeba6c3cc6468aa9e68))
* **registration:** Suomi.fi info text to invitation email ([4cc3610](https://github.com/City-of-Helsinki/linkedevents/commit/4cc36106d5c334b111f8d7bba36929f9e5ae4d0d))
* **registration:** User-friendlier web store API error message ([69da441](https://github.com/City-of-Helsinki/linkedevents/commit/69da441a99a8f3da2076eb2e4b46ed861dd5dcbb))


### Bug Fixes

* Allow to patch presence_status regardless of price groups ([0d7a4c0](https://github.com/City-of-Helsinki/linkedevents/commit/0d7a4c02a70563acf04d05d5474edd3e6cf993bb))
* **analytics:** Properly use the swappable knox token model ([8452c85](https://github.com/City-of-Helsinki/linkedevents/commit/8452c858ef7f7d7b90382d92d089dbd0a3c8853e))
* **analytics:** Unregister knox.AuthToken from admin site ([bae087f](https://github.com/City-of-Helsinki/linkedevents/commit/bae087f6f5becda8eeefa478e8601d999d150836))
* Change logger error to info ([bacec67](https://github.com/City-of-Helsinki/linkedevents/commit/bacec67dd46cb7c765eaf855607d42de1431c422))
* Clean all html tags from non-allowed fields ([cd2c469](https://github.com/City-of-Helsinki/linkedevents/commit/cd2c469a7ffd11b9829aff1953660e522e9d2851))
* Disable GDPR feature not working as intended ([cdfaaa5](https://github.com/City-of-Helsinki/linkedevents/commit/cdfaaa545f33754b39009e240d297ebfd8e90a4e))
* **docs:** Generate OpenAPI schema in staticbuilder ([ebc2794](https://github.com/City-of-Helsinki/linkedevents/commit/ebc2794d5a365f9a74fbac86168fb2e99c1cc340))
* **docs:** Remove unnecessary description parentheses ([b1e0a13](https://github.com/City-of-Helsinki/linkedevents/commit/b1e0a13da3741f09e311076ec701161d8bc9ba86))
* Enkora course expiry check and service image urls ([4155efe](https://github.com/City-of-Helsinki/linkedevents/commit/4155efeabacf236ed9001cb78c5ca61c44610312))
* **espoo:** Sanitize html from incoming texts ([91fca34](https://github.com/City-of-Helsinki/linkedevents/commit/91fca345b13175ad14922e4b2b8340eec70241dc))
* **events:** Fix error with x_ongoing_OR_set ([1453144](https://github.com/City-of-Helsinki/linkedevents/commit/14531444d9ffd3922a06219b844914e98dc3b5c3))
* **events:** Modeltranslation field reference fixes ([dde1994](https://github.com/City-of-Helsinki/linkedevents/commit/dde1994452c27451f87dfa987fe40aef5f3b1d1a))
* **events:** Proper ValidationError for invalid image id ([3fb28db](https://github.com/City-of-Helsinki/linkedevents/commit/3fb28dbfeac4b2093a2090554284e1d8d5a775de))
* **events:** Validation for duplicate event links ([8df7b1b](https://github.com/City-of-Helsinki/linkedevents/commit/8df7b1b201c43e052e159b663cac2bfc8be803ef))
* **regisration:** Check ancestor perms for accounts and merchants ([0510fcd](https://github.com/City-of-Helsinki/linkedevents/commit/0510fcd109aab37fba4c109d63cade3e1c0e4b6b))
* **registration:** Allow customer groups with zero price ([9a3e035](https://github.com/City-of-Helsinki/linkedevents/commit/9a3e03527b28777069591fe85d713dc5adba4808))
* **registration:** Safer mandatory field validation ([85a152d](https://github.com/City-of-Helsinki/linkedevents/commit/85a152d0ff2d68f3ea387f2962c9899289d74ef6))
* **registration:** Send VAT as decimal to Talpa ([854941b](https://github.com/City-of-Helsinki/linkedevents/commit/854941bc9fbbed7046dcc87f86c787717c8ee053))
* Terms_to_regex outputs correct regex for OR operator ([4e39021](https://github.com/City-of-Helsinki/linkedevents/commit/4e390218f46eb505ecd430a5acf51d3d0c90c6ef))


### Performance Improvements

* **registration:** Fix a couple of slow tests ([5bd124e](https://github.com/City-of-Helsinki/linkedevents/commit/5bd124e4e802e786390cfadb5c8e3f50fa2b3cd0))


### Dependencies

* Bump dependencies ([de365c1](https://github.com/City-of-Helsinki/linkedevents/commit/de365c198a7bee0b5f8bc2251e4a7fafe420f636))


### Documentation

* Add missing example for show_all_places parameter ([a7ab109](https://github.com/City-of-Helsinki/linkedevents/commit/a7ab1094269be3d2bdec70ae7235e84f9639f60e))
* **espoo:** Add docstrings, typehints, comments ([776fa83](https://github.com/City-of-Helsinki/linkedevents/commit/776fa8343ffff703fcfec459ee650535e712532a))
* Integrated swagger documentation ([834c7b3](https://github.com/City-of-Helsinki/linkedevents/commit/834c7b3fc4b7151d487d8919a1858bef1e8545d0))
* Remove links for trying out the filters in swagger docs ([0555ecb](https://github.com/City-of-Helsinki/linkedevents/commit/0555ecbac5379b8e86c7f1a6abb063071f1de23f))
* Static OpenAPI yaml generation ([c74cf99](https://github.com/City-of-Helsinki/linkedevents/commit/c74cf99eea9ab82a3331a7d98ab7e3375daa40fa))

## [3.7.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.7.0...linkedevents-v3.7.1) (2024-06-26)


### Bug Fixes

* Changes to Enkora place_map and error logging ([bb4328d](https://github.com/City-of-Helsinki/linkedevents/commit/bb4328d9eff713417cd7406de0d9dab32c13e744))
* Handle uncaught expection while processing Enkora event timestamps ([430522b](https://github.com/City-of-Helsinki/linkedevents/commit/430522b328bd7bcf06526b84ef6fad141d28f93d))
* **registration:** Allow large remaining capacities ([4a841e3](https://github.com/City-of-Helsinki/linkedevents/commit/4a841e399c8ff9a95c38d58174b0b71f10c05b03))

## [3.7.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.6.0...linkedevents-v3.7.0) (2024-06-24)


### Features

* **analytics:** Data_source endpoint to analytics api ([2e513f4](https://github.com/City-of-Helsinki/linkedevents/commit/2e513f4ed771a9af8f67bcf71a7b39feb59e2629))
* **registration:** Ics support for recurring events ([b355998](https://github.com/City-of-Helsinki/linkedevents/commit/b35599815a6712b4ba50b882107c0ddcddd6e94b))
* **registration:** Mandatory maximum attendee capacity ([b5e7fc2](https://github.com/City-of-Helsinki/linkedevents/commit/b5e7fc259c327c674d66360da6cf354e12f6e429))
* Scrub sensitive data through sentry_sdk ([7658f0e](https://github.com/City-of-Helsinki/linkedevents/commit/7658f0e322abe67383a6c175ef980b5b9e6ccaff))


### Bug Fixes

* Ensure correct default for checkout language ([6d388b2](https://github.com/City-of-Helsinki/linkedevents/commit/6d388b27ffa7a42ac9887762c8009a09fa059723))
* Ensure correct default for order language ([a8ce79f](https://github.com/City-of-Helsinki/linkedevents/commit/a8ce79ff60fabf12ecdca44ea314ee1c008c9de9))
* **registration:** Validate PriceGroup description max_length ([c03ccd4](https://github.com/City-of-Helsinki/linkedevents/commit/c03ccd47a4f6891d5094e189d454bec14e014f14))
* Use correct timezone for lastValidPurchaseDateTime ([2531a92](https://github.com/City-of-Helsinki/linkedevents/commit/2531a921918c4d4c908acf7b2b8c8a100640050b))
* Use geomodelserializer in analytics api ([6e2e6f0](https://github.com/City-of-Helsinki/linkedevents/commit/6e2e6f09388b79a3f54cd52815e8707f441b1901))

## [3.6.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.5.0...linkedevents-v3.6.0) (2024-06-11)


### Features

* Action endpoints for getting merchants and accounts ([4722c52](https://github.com/City-of-Helsinki/linkedevents/commit/4722c5206ec33f4c17d472a43c3a040e7d44bf2c))
* Add lang parameter to checkout URLs ([dd4da32](https://github.com/City-of-Helsinki/linkedevents/commit/dd4da325623f2a6f556b68b0294913996f73a5dc))
* Add name and address_locality fields to analytics API ([507287b](https://github.com/City-of-Helsinki/linkedevents/commit/507287bf65cfd26d2afc28e863c70a62009d1850))
* Allow multiple accounts per organization ([90e13e2](https://github.com/City-of-Helsinki/linkedevents/commit/90e13e2bc23be6d9710568eb4a701a3198a5ec91))
* Allow multiple merchants per organization ([99bbece](https://github.com/City-of-Helsinki/linkedevents/commit/99bbece707740e490182c7cfa7c67ba0b30562fd))
* Always use the partial refund Talpa endpoint ([42835c6](https://github.com/City-of-Helsinki/linkedevents/commit/42835c69d6082372c950f73daf51598172369afb))
* Check order and payment before refunds ([3da4bcb](https://github.com/City-of-Helsinki/linkedevents/commit/3da4bcb31045c177abbf78c64058dd61d7ca8ff3))
* Command for removing expired admin permissions ([244db58](https://github.com/City-of-Helsinki/linkedevents/commit/244db5837fa44762a0e91d0283eed0c776c10f88))
* Don't allow cancelling event with payments ([afa6b2b](https://github.com/City-of-Helsinki/linkedevents/commit/afa6b2bd8fa0a0ba58602645b73c496274295ab9))
* **events-api:** Match audience in keyword_* filters ([0b42f0b](https://github.com/City-of-Helsinki/linkedevents/commit/0b42f0b5e671202379b28b092181188a6a981be6))
* Filtering by modified time to data analytics api ([4c2fd93](https://github.com/City-of-Helsinki/linkedevents/commit/4c2fd935efe6d68351a1735ead206c46565b299d))
* **gdpr-api:** Add translations to gdpr data ([95120f9](https://github.com/City-of-Helsinki/linkedevents/commit/95120f984b8a1a8f48a9274f7f355dbe592cb277))
* Merchant and account selections for registration ([5bfd796](https://github.com/City-of-Helsinki/linkedevents/commit/5bfd796824cc68df175c5b50aa2b270808275bd8))
* Prevent deleting signup with refund or cancellation ([2c17cb3](https://github.com/City-of-Helsinki/linkedevents/commit/2c17cb385b2d7ccf4cdd39c4c9e28e85fcabf453))
* Refund and cancel payment through webhooks ([8ab3d92](https://github.com/City-of-Helsinki/linkedevents/commit/8ab3d920c8c25e7411a75f448bb874d6c9c38790))
* Remove webhook attendee_status update ([34420ed](https://github.com/City-of-Helsinki/linkedevents/commit/34420edd1856d9092049b162583f72fb74b557ff))
* Rest api for data analytics ([6559870](https://github.com/City-of-Helsinki/linkedevents/commit/655987048d2fd75529759fa8507d934f4cb16b55))
* Use new enkora api translations endpoint ([55c8c6f](https://github.com/City-of-Helsinki/linkedevents/commit/55c8c6f3c6db7573fc99ccd1c74fd577e21492f3))
* Vat code mapping for vat percentage ([16b67bb](https://github.com/City-of-Helsinki/linkedevents/commit/16b67bb759be5b52db4add44c21beffdaa4009d0))


### Bug Fixes

* Catch GDALException when receiving a bad srid in query params ([66a19eb](https://github.com/City-of-Helsinki/linkedevents/commit/66a19eb782ee9ca756d1ea73aaacd0b5c2b425ea))
* Don't always include all translated fields ([79051b7](https://github.com/City-of-Helsinki/linkedevents/commit/79051b716b26f07432931d815a22db06dd64f062))

## [3.5.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.4.1...linkedevents-v3.5.0) (2024-05-28)


### Features

* Add create_instant_refunds method to WebStoreOrderAPIClient ([1c9842c](https://github.com/City-of-Helsinki/linkedevents/commit/1c9842c6c66c4d22e311a91afbb88fd93814b73c))
* Add readiness and healthz endpoints ([5a6a229](https://github.com/City-of-Helsinki/linkedevents/commit/5a6a2297ad4785ab409e91890ecbb31ff3a8aa02))
* Allow partial signup payment refunds ([2e4c25a](https://github.com/City-of-Helsinki/linkedevents/commit/2e4c25a498c8de8ef4d526cb1115377b94087ecb))
* Allow registration admin to signup to closed enrolment ([56fb1ab](https://github.com/City-of-Helsinki/linkedevents/commit/56fb1ab6c509d4ede092abc0333ad8d98d28883c))
* Cancel signups on event deletion or cancellation ([a898459](https://github.com/City-of-Helsinki/linkedevents/commit/a898459ae1f0ccf08adda11389dbbc1af88ebbd5))
* Create new merchant in Talpa if Paytrail merchant ID changed ([17b31af](https://github.com/City-of-Helsinki/linkedevents/commit/17b31af63a150015311ca8161c1dc6d01aced474))
* Create product mapping if missing during signup ([ff52b15](https://github.com/City-of-Helsinki/linkedevents/commit/ff52b154f2d97d20ce5d7bfcd807702e47c50638))
* Don't require organization membership from superusers ([23ea303](https://github.com/City-of-Helsinki/linkedevents/commit/23ea3035ffb39af0a6f436ca942c85264ed080f3))
* Improve payment refund and cancellation processing ([d1b0a17](https://github.com/City-of-Helsinki/linkedevents/commit/d1b0a177f849e9f9b088ddd1ef59b7b0fc24a157))
* Move signups to attending on capacity increase ([5fd2ded](https://github.com/City-of-Helsinki/linkedevents/commit/5fd2deda47a8e97577799231693c9cf2e20dfbb2))
* Remove apikey auth from web store webhooks ([6a712f5](https://github.com/City-of-Helsinki/linkedevents/commit/6a712f5e06512daf6464a4d6a87edf6879712765))
* Remove helmet importer ([473c7bd](https://github.com/City-of-Helsinki/linkedevents/commit/473c7bd121e4e2e1dcad8115df60fcd2cb17b3f5))
* Sentry returns git commit hash ([5b7b4b4](https://github.com/City-of-Helsinki/linkedevents/commit/5b7b4b4e03205be5d4ca6b3c1e535c474dc9370a))
* Store orderItemId from web store response ([d59dbee](https://github.com/City-of-Helsinki/linkedevents/commit/d59dbee24d89835ff729138f53528548adac8977))
* Update product mapping if Talpa merchant ID is changed ([5e91cec](https://github.com/City-of-Helsinki/linkedevents/commit/5e91cecb7c8cf0e43ae2279db658989ef6013910))
* Use LINKED_EVENTS_UI_URL as merchant.url ([5e885c0](https://github.com/City-of-Helsinki/linkedevents/commit/5e885c0113b5e2ca7e0e843f4f6d7b9f33e60ecc))


### Bug Fixes

* Change Enkora importer date interval and yso mappings ([46b7e4a](https://github.com/City-of-Helsinki/linkedevents/commit/46b7e4a368bf62cf1bfdd24364ffbd789d23ce6b))


### Dependencies

* Upgrade dependencies ([2949084](https://github.com/City-of-Helsinki/linkedevents/commit/2949084a37cdf81577733d86aab59224d6c16601))


### Documentation

* Update importer documentation ([d0e8dc0](https://github.com/City-of-Helsinki/linkedevents/commit/d0e8dc05c03dd3e5a1f23be9e22aa916c3dbd249))

## [3.4.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.4.0...linkedevents-v3.4.1) (2024-05-02)


### Bug Fixes

* Broken graph.preferredLabel call in YSO importer ([a7c012b](https://github.com/City-of-Helsinki/linkedevents/commit/a7c012b4ca16622f09c116832a057c9e9d5dbd48))
* Use https for importing yso keywords ([1f95b42](https://github.com/City-of-Helsinki/linkedevents/commit/1f95b424e865d46428f6ffcbe44c9a679eea689e))
* Use https for tprek importer ([d0c5f42](https://github.com/City-of-Helsinki/linkedevents/commit/d0c5f429554bcf9860d8ba14d7d9cf5abe9570d4))

## [3.4.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.3.1...linkedevents-v3.4.0) (2024-04-23)


### Features

* Accounts to API ([7cf83a7](https://github.com/City-of-Helsinki/linkedevents/commit/7cf83a73722058bfe8058c4a7398f9b3b1d66bac))
* Add client for the Talpa Product Experience API ([196b278](https://github.com/City-of-Helsinki/linkedevents/commit/196b278a3be8a875912a996712c98c4bc1182981))
* Add refund request to WebStorePaymentAPIClient ([fcd6073](https://github.com/City-of-Helsinki/linkedevents/commit/fcd60736d0332a08868c908c0778deba76691dae))
* Add Talpa accounts to Django admin ([2258030](https://github.com/City-of-Helsinki/linkedevents/commit/2258030b16497f51a9236b8bd16f1380422d7ca9))
* Create Talpa product mapping and accounting for paid registrations ([4988630](https://github.com/City-of-Helsinki/linkedevents/commit/4988630b30c51e11243838610cc7eaa238f88441))
* Don't update merchant in Talpa if data has not changed ([f2cd537](https://github.com/City-of-Helsinki/linkedevents/commit/f2cd537df410f598cf4ad23892ae8512985e3c65))
* Further Enkora importer improvements as agreed with KUVA/Liikunta ([4579fdd](https://github.com/City-of-Helsinki/linkedevents/commit/4579fddc3cabf54a0f25c13e3d79fa432378e0bd))
* Refund cancelled paid signups ([0fc3431](https://github.com/City-of-Helsinki/linkedevents/commit/0fc34311f4134cdacce2bbe9996a8def02e605d8))


### Bug Fixes

* Add missing recurring event cancellation and refund texts ([dfd24c2](https://github.com/City-of-Helsinki/linkedevents/commit/dfd24c2f4b9a6d1a95673cf6055443a502ede1cb))
* Add missing recurring event payment expiration texts ([5fec021](https://github.com/City-of-Helsinki/linkedevents/commit/5fec021454a5256ee4b290865427773a1bbfb0d1))
* Allow multiple product mappings for merchants and accounts ([fc37fe7](https://github.com/City-of-Helsinki/linkedevents/commit/fc37fe73a094aa535b076b8f4aeeb11e1907bc02))
* Financial admin with admin role can POST or PUT organization data ([ea035a5](https://github.com/City-of-Helsinki/linkedevents/commit/ea035a5ea0a705f1acd8aa71943fe64a1c027f88))
* Flaky notification date and time format tests ([cac3f3d](https://github.com/City-of-Helsinki/linkedevents/commit/cac3f3d88201eebca6a9fa3839024a715a79dda8))
* Improve Swedish translations ([45d3e49](https://github.com/City-of-Helsinki/linkedevents/commit/45d3e49e81ef157fd54c12c717449f6e6e523144))
* Make merchant_id a read_only field in API ([dec1438](https://github.com/City-of-Helsinki/linkedevents/commit/dec1438487a7a4d5a7c05706fda6bc578838e39b))
* Mark transferred signup with payment as attending ([360ac2d](https://github.com/City-of-Helsinki/linkedevents/commit/360ac2dc8378003cd688c1a6fad4dd0cfd2334e7))
* Signup unpaid order cancellation ([234f917](https://github.com/City-of-Helsinki/linkedevents/commit/234f917a7cc386c2c4bd6823e8d7ec7c9305c40d))


### Dependencies

* Upgrade dependencies to newer versions ([0816f1f](https://github.com/City-of-Helsinki/linkedevents/commit/0816f1fc7656c0f3b273aae72caf6bb401bf9d6a))

## [3.3.1](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.3.0...linkedevents-v3.3.1) (2024-03-27)


### Bug Fixes

* Use sort in error log ([5adbb7d](https://github.com/City-of-Helsinki/linkedevents/commit/5adbb7d05990069d14db2fc589641d5b12ac7fe9))

## [3.3.0](https://github.com/City-of-Helsinki/linkedevents/compare/linkedevents-v3.2.0...linkedevents-v3.3.0) (2024-03-26)


### Features

* Allow only same VAT percentage for registration price groups ([f715b0c](https://github.com/City-of-Helsinki/linkedevents/commit/f715b0c09ca675f1f874c22a19024406f724365c))
* Use the same VAT percentage in registration price group admin ([845a705](https://github.com/City-of-Helsinki/linkedevents/commit/845a705ca0927cde50db989aa270cef632d50852))


### Bug Fixes

* Make espoo importer ignore orphaned events ([e06238c](https://github.com/City-of-Helsinki/linkedevents/commit/e06238c03b81e23e49182d2934fa35d791ec36d5))
