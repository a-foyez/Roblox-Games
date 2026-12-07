# Methods: Samurai flame mode

Exact steps for things done more than once.

## Fresh-load check after a ModuleScript edit
1. In execute_luau, require a :Clone() of the module parented beside it (Edit caches requires), read the new values, destroy the clone (lessons 76).
