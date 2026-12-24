# Function sampling: main

250 lists from `qwen2.5-coder:7b-instruct-q4_K_M`, 20 functions requested per list.

| List | Written | Counted | Valid by the paper's rules | Distinct | Distinct also in GPT5.4 list | Benchmark behaviours produced | Tokens | Minutes | Ended |
|---|---|---|---|---|---|---|---|---|---|
| int_to_int #0 | 19 | 18 | 17 | 15 | 5 | 1/10 | 336 | 0.6 | stop |
| two_ints_to_int #0 | 19 | 19 | 14 | 19 | 7 | 0/10 | 390 | 0.6 | stop |
| str_to_str #0 | 19 | 18 | 18 | 17 | 17 | 1/10 | 371 | 0.5 | stop |
| list_to_int #0 | 20 | 18 | 16 | 18 | 7 | 0/10 | 560 | 0.9 | stop |
| two_bools_to_bool #0 | 17 | 17 | 17 | 9 | 9 | 3/7 | 361 | 0.5 | stop |
| int_to_int #1 | 20 | 20 | 19 | 18 | 8 | 1/10 | 404 | 0.6 | stop |
| two_ints_to_int #1 | 18 | 14 | 9 | 14 | 5 | 0/10 | 398 | 0.6 | stop |
| str_to_str #1 | 19 | 19 | 19 | 19 | 12 | 0/10 | 384 | 0.5 | stop |
| list_to_int #1 | 19 | 10 | 6 | 10 | 4 | 1/10 | 393 | 0.6 | stop |
| two_bools_to_bool #1 | 20 | 20 | 20 | 11 | 11 | 6/7 | 470 | 0.7 | stop |
| int_to_int #2 | 20 | 20 | 20 | 18 | 8 | 0/10 | 368 | 0.5 | stop |
| two_ints_to_int #2 | 18 | 17 | 12 | 15 | 5 | 0/10 | 374 | 0.6 | stop |
| str_to_str #2 | 20 | 19 | 19 | 19 | 15 | 1/10 | 380 | 0.6 | stop |
| list_to_int #2 | 18 | 17 | 10 | 17 | 10 | 1/10 | 467 | 0.7 | stop |
| two_bools_to_bool #2 | 20 | 20 | 20 | 14 | 14 | 5/7 | 435 | 0.7 | stop |
| int_to_int #3 | 17 | 13 | 10 | 13 | 5 | 1/10 | 438 | 0.7 | stop |
| two_ints_to_int #3 | 19 | 13 | 9 | 13 | 3 | 0/10 | 674 | 1.0 | stop |
| str_to_str #3 | 18 | 18 | 18 | 18 | 13 | 0/10 | 369 | 0.6 | stop |
| list_to_int #3 | 20 | 18 | 16 | 18 | 8 | 1/10 | 378 | 0.6 | stop |
| two_bools_to_bool #3 | 17 | 17 | 17 | 13 | 13 | 5/7 | 359 | 0.6 | stop |
| int_to_int #4 | 20 | 18 | 15 | 16 | 5 | 1/10 | 494 | 0.8 | stop |
| two_ints_to_int #4 | 20 | 18 | 12 | 17 | 5 | 0/10 | 468 | 0.7 | stop |
| str_to_str #4 | 19 | 19 | 19 | 18 | 11 | 1/10 | 412 | 0.6 | stop |
| list_to_int #4 | 20 | 20 | 14 | 20 | 13 | 1/10 | 501 | 0.8 | stop |
| two_bools_to_bool #4 | 18 | 18 | 18 | 11 | 11 | 7/7 | 401 | 0.6 | stop |
| int_to_int #5 | 17 | 12 | 10 | 12 | 3 | 0/10 | 499 | 0.7 | stop |
| two_ints_to_int #5 | 18 | 14 | 11 | 14 | 6 | 0/10 | 467 | 0.6 | stop |
| str_to_str #5 | 20 | 18 | 16 | 18 | 10 | 0/10 | 280 | 0.4 | stop |
| list_to_int #5 | 16 | 16 | 9 | 15 | 4 | 0/10 | 439 | 0.6 | stop |
| two_bools_to_bool #5 | 16 | 16 | 16 | 9 | 9 | 6/7 | 449 | 0.6 | stop |
| int_to_int #6 | 19 | 18 | 17 | 18 | 5 | 1/10 | 388 | 0.5 | stop |
| two_ints_to_int #6 | 18 | 18 | 14 | 18 | 8 | 0/10 | 392 | 0.5 | stop |
| str_to_str #6 | 19 | 13 | 13 | 13 | 12 | 0/10 | 398 | 0.5 | stop |
| list_to_int #6 | 19 | 15 | 15 | 13 | 11 | 1/10 | 462 | 0.6 | stop |
| two_bools_to_bool #6 | 20 | 20 | 20 | 10 | 10 | 4/7 | 496 | 0.7 | stop |
| int_to_int #7 | 18 | 18 | 17 | 17 | 7 | 1/10 | 461 | 0.6 | stop |
| two_ints_to_int #7 | 20 | 20 | 19 | 20 | 11 | 1/10 | 513 | 0.7 | stop |
| str_to_str #7 | 17 | 14 | 14 | 14 | 11 | 1/10 | 352 | 0.6 | stop |
| list_to_int #7 | 20 | 20 | 19 | 19 | 11 | 1/10 | 519 | 0.8 | stop |
| two_bools_to_bool #7 | 20 | 18 | 18 | 9 | 9 | 4/7 | 410 | 0.6 | stop |
| int_to_int #8 | 20 | 20 | 16 | 17 | 7 | 1/10 | 386 | 0.6 | stop |
| two_ints_to_int #8 | 18 | 17 | 13 | 17 | 7 | 0/10 | 435 | 0.6 | stop |
| str_to_str #8 | 20 | 8 | 8 | 8 | 7 | 0/10 | 346 | 0.5 | stop |
| list_to_int #8 | 18 | 18 | 9 | 16 | 6 | 1/10 | 496 | 0.7 | stop |
| two_bools_to_bool #8 | 17 | 16 | 16 | 12 | 12 | 7/7 | 371 | 0.5 | stop |
| int_to_int #9 | 17 | 11 | 10 | 10 | 4 | 1/10 | 328 | 0.5 | stop |
| two_ints_to_int #9 | 18 | 15 | 14 | 15 | 5 | 0/10 | 428 | 0.6 | stop |
| str_to_str #9 | 18 | 18 | 18 | 18 | 12 | 1/10 | 361 | 0.5 | stop |
| list_to_int #9 | 19 | 16 | 13 | 16 | 9 | 1/10 | 522 | 0.7 | stop |
| two_bools_to_bool #9 | 18 | 18 | 18 | 7 | 7 | 5/7 | 426 | 0.6 | stop |
| int_to_int #10 | 20 | 20 | 20 | 19 | 6 | 1/10 | 361 | 0.5 | stop |
| two_ints_to_int #10 | 19 | 19 | 14 | 19 | 7 | 0/10 | 400 | 0.6 | stop |
| str_to_str #10 | 18 | 18 | 18 | 18 | 12 | 0/10 | 368 | 0.5 | stop |
| list_to_int #10 | 20 | 20 | 17 | 19 | 12 | 3/10 | 476 | 0.6 | stop |
| two_bools_to_bool #10 | 17 | 17 | 17 | 10 | 10 | 7/7 | 385 | 0.5 | stop |
| int_to_int #11 | 18 | 18 | 17 | 15 | 3 | 1/10 | 326 | 0.4 | stop |
| two_ints_to_int #11 | 19 | 17 | 14 | 17 | 6 | 0/10 | 403 | 0.5 | stop |
| str_to_str #11 | 19 | 17 | 17 | 16 | 11 | 0/10 | 384 | 0.5 | stop |
| list_to_int #11 | 19 | 19 | 13 | 17 | 9 | 1/10 | 452 | 0.6 | stop |
| two_bools_to_bool #11 | 20 | 20 | 6 | 9 | 5 | 4/7 | 582 | 0.8 | stop |
| int_to_int #12 | 20 | 20 | 20 | 16 | 9 | 0/10 | 364 | 0.5 | stop |
| two_ints_to_int #12 | 19 | 19 | 14 | 19 | 5 | 0/10 | 387 | 0.6 | stop |
| str_to_str #12 | 19 | 18 | 18 | 18 | 12 | 0/10 | 400 | 0.6 | stop |
| list_to_int #12 | 20 | 10 | 6 | 10 | 6 | 1/10 | 549 | 0.8 | stop |
| two_bools_to_bool #12 | 18 | 18 | 18 | 9 | 9 | 6/7 | 395 | 0.6 | stop |
| int_to_int #13 | 18 | 18 | 18 | 13 | 5 | 1/10 | 332 | 0.5 | stop |
| two_ints_to_int #13 | 19 | 19 | 14 | 19 | 6 | 0/10 | 391 | 0.5 | stop |
| str_to_str #13 | 19 | 18 | 18 | 17 | 11 | 0/10 | 387 | 0.6 | stop |
| list_to_int #13 | 19 | 11 | 8 | 11 | 6 | 1/10 | 499 | 0.7 | stop |
| two_bools_to_bool #13 | 18 | 18 | 18 | 10 | 10 | 6/7 | 450 | 0.7 | stop |
| int_to_int #14 | 18 | 17 | 17 | 15 | 6 | 1/10 | 331 | 0.5 | stop |
| two_ints_to_int #14 | 20 | 20 | 15 | 20 | 4 | 0/10 | 436 | 0.7 | stop |
| str_to_str #14 | 19 | 18 | 18 | 18 | 12 | 0/10 | 400 | 0.7 | stop |
| list_to_int #14 | 20 | 20 | 18 | 20 | 10 | 1/10 | 502 | 0.8 | stop |
| two_bools_to_bool #14 | 20 | 15 | 11 | 11 | 10 | 5/7 | 544 | 0.8 | stop |
| int_to_int #15 | 19 | 19 | 19 | 17 | 5 | 1/10 | 334 | 0.5 | stop |
| two_ints_to_int #15 | 18 | 15 | 10 | 15 | 5 | 0/10 | 369 | 0.5 | stop |
| str_to_str #15 | 18 | 18 | 17 | 18 | 13 | 0/10 | 419 | 0.6 | stop |
| list_to_int #15 | 19 | 18 | 13 | 15 | 7 | 1/10 | 401 | 0.6 | stop |
| two_bools_to_bool #15 | 19 | 19 | 19 | 9 | 9 | 6/7 | 470 | 0.7 | stop |
| int_to_int #16 | 18 | 13 | 12 | 13 | 5 | 1/10 | 545 | 0.8 | stop |
| two_ints_to_int #16 | 20 | 18 | 13 | 18 | 6 | 0/10 | 443 | 0.7 | stop |
| str_to_str #16 | 17 | 17 | 17 | 17 | 8 | 0/10 | 322 | 0.5 | stop |
| list_to_int #16 | 21 | 20 | 13 | 20 | 7 | 0/10 | 562 | 0.9 | stop |
| two_bools_to_bool #16 | 18 | 5 | 5 | 5 | 5 | 4/7 | 478 | 0.7 | stop |
| int_to_int #17 | 19 | 13 | 13 | 13 | 7 | 1/10 | 447 | 0.6 | stop |
| two_ints_to_int #17 | 20 | 18 | 13 | 16 | 5 | 0/10 | 438 | 0.6 | stop |
| str_to_str #17 | 20 | 20 | 20 | 19 | 14 | 1/10 | 400 | 0.5 | stop |
| list_to_int #17 | 20 | 20 | 13 | 19 | 7 | 1/10 | 505 | 0.7 | stop |
| two_bools_to_bool #17 | 18 | 18 | 18 | 12 | 12 | 7/7 | 438 | 0.6 | stop |
| int_to_int #18 | 17 | 14 | 11 | 14 | 4 | 1/10 | 463 | 0.6 | stop |
| two_ints_to_int #18 | 20 | 20 | 15 | 18 | 7 | 0/10 | 505 | 0.7 | stop |
| str_to_str #18 | 18 | 13 | 13 | 13 | 12 | 0/10 | 360 | 0.5 | stop |
| list_to_int #18 | 18 | 18 | 15 | 14 | 7 | 1/10 | 430 | 0.6 | stop |
| two_bools_to_bool #18 | 17 | 8 | 8 | 7 | 7 | 5/7 | 438 | 0.6 | stop |
| int_to_int #19 | 20 | 19 | 15 | 16 | 6 | 1/10 | 323 | 0.4 | stop |
| two_ints_to_int #19 | 18 | 13 | 8 | 13 | 5 | 0/10 | 396 | 0.5 | stop |
| str_to_str #19 | 18 | 18 | 18 | 18 | 16 | 1/10 | 323 | 0.4 | stop |
| list_to_int #19 | 17 | 16 | 13 | 15 | 4 | 0/10 | 420 | 0.6 | stop |
| two_bools_to_bool #19 | 18 | 17 | 17 | 8 | 8 | 5/7 | 381 | 0.5 | stop |
| int_to_int #20 | 20 | 20 | 19 | 18 | 3 | 0/10 | 244 | 0.3 | stop |
| two_ints_to_int #20 | 20 | 20 | 16 | 18 | 5 | 0/10 | 486 | 0.7 | stop |
| str_to_str #20 | 20 | 12 | 12 | 12 | 10 | 1/10 | 367 | 0.5 | stop |
| list_to_int #20 | 19 | 13 | 7 | 13 | 4 | 0/10 | 536 | 0.8 | stop |
| two_bools_to_bool #20 | 20 | 20 | 20 | 13 | 13 | 7/7 | 474 | 0.7 | stop |
| int_to_int #21 | 20 | 20 | 19 | 17 | 6 | 1/10 | 362 | 0.5 | stop |
| two_ints_to_int #21 | 20 | 19 | 14 | 19 | 5 | 0/10 | 458 | 0.7 | stop |
| str_to_str #21 | 19 | 18 | 17 | 18 | 10 | 0/10 | 379 | 0.7 | stop |
| list_to_int #21 | 19 | 8 | 6 | 8 | 5 | 0/10 | 433 | 0.8 | stop |
| two_bools_to_bool #21 | 19 | 19 | 19 | 9 | 9 | 5/7 | 389 | 0.6 | stop |
| int_to_int #22 | 20 | 19 | 18 | 19 | 7 | 1/10 | 449 | 0.8 | stop |
| two_ints_to_int #22 | 19 | 18 | 16 | 18 | 7 | 0/10 | 540 | 0.9 | stop |
| str_to_str #22 | 20 | 19 | 19 | 17 | 11 | 2/10 | 523 | 1.0 | stop |
| list_to_int #22 | 20 | 18 | 16 | 17 | 12 | 2/10 | 505 | 0.9 | stop |
| two_bools_to_bool #22 | 20 | 20 | 20 | 10 | 10 | 7/7 | 447 | 0.6 | stop |
| int_to_int #23 | 18 | 16 | 13 | 16 | 5 | 1/10 | 391 | 0.5 | stop |
| two_ints_to_int #23 | 17 | 13 | 11 | 13 | 5 | 0/10 | 393 | 0.6 | stop |
| str_to_str #23 | 18 | 17 | 17 | 17 | 11 | 0/10 | 598 | 0.9 | stop |
| list_to_int #23 | 19 | 18 | 7 | 16 | 6 | 1/10 | 504 | 0.7 | stop |
| two_bools_to_bool #23 | 18 | 18 | 18 | 12 | 12 | 7/7 | 373 | 0.5 | stop |
| int_to_int #24 | 20 | 20 | 20 | 18 | 5 | 1/10 | 366 | 0.5 | stop |
| two_ints_to_int #24 | 17 | 17 | 13 | 17 | 5 | 0/10 | 362 | 0.5 | stop |
| str_to_str #24 | 19 | 16 | 16 | 16 | 12 | 0/10 | 693 | 1.0 | stop |
| list_to_int #24 | 18 | 12 | 9 | 12 | 7 | 2/10 | 474 | 0.7 | stop |
| two_bools_to_bool #24 | 18 | 18 | 18 | 9 | 9 | 5/7 | 380 | 0.5 | stop |
| int_to_int #25 | 20 | 20 | 20 | 17 | 5 | 0/10 | 381 | 0.6 | stop |
| two_ints_to_int #25 | 18 | 12 | 7 | 12 | 3 | 0/10 | 512 | 0.7 | stop |
| str_to_str #25 | 19 | 19 | 18 | 19 | 14 | 1/10 | 397 | 0.6 | stop |
| list_to_int #25 | 18 | 9 | 5 | 9 | 4 | 0/10 | 550 | 0.8 | stop |
| two_bools_to_bool #25 | 20 | 20 | 20 | 12 | 12 | 7/7 | 435 | 0.6 | stop |
| int_to_int #26 | 18 | 15 | 14 | 14 | 4 | 1/10 | 403 | 0.6 | stop |
| two_ints_to_int #26 | 18 | 16 | 11 | 16 | 6 | 0/10 | 444 | 0.7 | stop |
| str_to_str #26 | 18 | 16 | 15 | 16 | 5 | 0/10 | 503 | 0.7 | stop |
| list_to_int #26 | 19 | 17 | 10 | 17 | 6 | 0/10 | 430 | 0.6 | stop |
| two_bools_to_bool #26 | 17 | 13 | 13 | 8 | 8 | 6/7 | 410 | 0.6 | stop |
| int_to_int #27 | 20 | 14 | 14 | 11 | 6 | 1/10 | 407 | 0.6 | stop |
| two_ints_to_int #27 | 20 | 16 | 11 | 16 | 6 | 0/10 | 484 | 0.7 | stop |
| str_to_str #27 | 20 | 20 | 20 | 20 | 11 | 0/10 | 385 | 0.5 | stop |
| list_to_int #27 | 18 | 14 | 7 | 14 | 6 | 1/10 | 462 | 0.7 | stop |
| two_bools_to_bool #27 | 16 | 16 | 16 | 7 | 7 | 5/7 | 339 | 0.5 | stop |
| int_to_int #28 | 20 | 14 | 14 | 14 | 4 | 0/10 | 352 | 0.5 | stop |
| two_ints_to_int #28 | 18 | 14 | 11 | 12 | 6 | 0/10 | 361 | 0.6 | stop |
| str_to_str #28 | 20 | 19 | 19 | 17 | 8 | 0/10 | 377 | 0.5 | stop |
| list_to_int #28 | 22 | 14 | 10 | 14 | 3 | 0/10 | 930 | 1.4 | stop |
| two_bools_to_bool #28 | 18 | 18 | 18 | 9 | 9 | 6/7 | 506 | 0.7 | stop |
| int_to_int #29 | 19 | 16 | 13 | 16 | 4 | 1/10 | 450 | 0.7 | stop |
| two_ints_to_int #29 | 18 | 18 | 18 | 17 | 6 | 0/10 | 506 | 0.7 | stop |
| str_to_str #29 | 19 | 16 | 15 | 16 | 9 | 0/10 | 489 | 0.7 | stop |
| list_to_int #29 | 18 | 15 | 12 | 15 | 9 | 0/10 | 503 | 0.7 | stop |
| two_bools_to_bool #29 | 20 | 20 | 20 | 14 | 14 | 7/7 | 400 | 0.6 | stop |
| int_to_int #30 | 17 | 16 | 14 | 16 | 6 | 1/10 | 398 | 0.6 | stop |
| two_ints_to_int #30 | 17 | 17 | 15 | 17 | 5 | 0/10 | 405 | 0.6 | stop |
| str_to_str #30 | 18 | 15 | 15 | 15 | 12 | 0/10 | 435 | 0.6 | stop |
| list_to_int #30 | 18 | 15 | 12 | 15 | 8 | 1/10 | 546 | 0.8 | stop |
| two_bools_to_bool #30 | 20 | 20 | 20 | 12 | 12 | 5/7 | 436 | 0.6 | stop |
| int_to_int #31 | 18 | 17 | 15 | 13 | 4 | 1/10 | 506 | 0.7 | stop |
| two_ints_to_int #31 | 18 | 14 | 9 | 14 | 5 | 0/10 | 378 | 0.5 | stop |
| str_to_str #31 | 20 | 19 | 18 | 19 | 11 | 0/10 | 675 | 1.0 | stop |
| list_to_int #31 | 18 | 14 | 10 | 14 | 5 | 2/10 | 439 | 0.6 | stop |
| two_bools_to_bool #31 | 20 | 20 | 18 | 12 | 10 | 6/7 | 455 | 0.7 | stop |
| int_to_int #32 | 18 | 13 | 11 | 13 | 4 | 1/10 | 544 | 0.8 | stop |
| two_ints_to_int #32 | 20 | 20 | 18 | 19 | 6 | 0/10 | 578 | 0.8 | stop |
| str_to_str #32 | 20 | 20 | 20 | 20 | 18 | 2/10 | 425 | 0.7 | stop |
| list_to_int #32 | 18 | 14 | 9 | 13 | 7 | 2/10 | 484 | 0.8 | stop |
| two_bools_to_bool #32 | 18 | 18 | 18 | 8 | 8 | 4/7 | 458 | 0.7 | stop |
| int_to_int #33 | 20 | 17 | 16 | 15 | 7 | 0/10 | 365 | 0.6 | stop |
| two_ints_to_int #33 | 19 | 13 | 11 | 13 | 5 | 0/10 | 403 | 0.6 | stop |
| str_to_str #33 | 18 | 18 | 18 | 18 | 12 | 1/10 | 304 | 0.5 | stop |
| list_to_int #33 | 19 | 18 | 13 | 18 | 8 | 1/10 | 471 | 0.9 | stop |
| two_bools_to_bool #33 | 19 | 19 | 19 | 9 | 9 | 6/7 | 431 | 0.9 | stop |
| int_to_int #34 | 18 | 18 | 15 | 18 | 6 | 1/10 | 471 | 0.8 | stop |
| two_ints_to_int #34 | 18 | 17 | 13 | 17 | 7 | 0/10 | 373 | 0.5 | stop |
| str_to_str #34 | 18 | 18 | 18 | 18 | 10 | 1/10 | 432 | 0.6 | stop |
| list_to_int #34 | 18 | 16 | 11 | 16 | 8 | 1/10 | 465 | 0.6 | stop |
| two_bools_to_bool #34 | 17 | 17 | 17 | 8 | 8 | 6/7 | 363 | 0.5 | stop |
| int_to_int #35 | 18 | 18 | 17 | 17 | 5 | 1/10 | 464 | 0.6 | stop |
| two_ints_to_int #35 | 17 | 15 | 13 | 15 | 5 | 0/10 | 384 | 0.5 | stop |
| str_to_str #35 | 20 | 20 | 19 | 20 | 13 | 0/10 | 384 | 0.5 | stop |
| list_to_int #35 | 20 | 18 | 12 | 16 | 7 | 1/10 | 379 | 0.5 | stop |
| two_bools_to_bool #35 | 18 | 13 | 13 | 9 | 9 | 6/7 | 467 | 0.6 | stop |
| int_to_int #36 | 17 | 13 | 12 | 13 | 5 | 1/10 | 432 | 0.6 | stop |
| two_ints_to_int #36 | 18 | 17 | 13 | 17 | 7 | 0/10 | 401 | 0.5 | stop |
| str_to_str #36 | 18 | 18 | 0 | 18 | 12 | 1/10 | 382 | 0.5 | stop |
| list_to_int #36 | 18 | 7 | 3 | 7 | 3 | 1/10 | 492 | 0.7 | stop |
| two_bools_to_bool #36 | 17 | 15 | 15 | 10 | 10 | 6/7 | 377 | 0.5 | stop |
| int_to_int #37 | 19 | 19 | 19 | 15 | 5 | 1/10 | 346 | 0.5 | stop |
| two_ints_to_int #37 | 21 | 21 | 16 | 21 | 8 | 0/10 | 459 | 0.7 | stop |
| str_to_str #37 | 21 | 20 | 20 | 20 | 11 | 1/10 | 458 | 0.7 | stop |
| list_to_int #37 | 20 | 7 | 3 | 7 | 2 | 0/10 | 321 | 0.5 | stop |
| two_bools_to_bool #37 | 18 | 12 | 12 | 8 | 8 | 6/7 | 526 | 0.8 | stop |
| int_to_int #38 | 19 | 14 | 12 | 13 | 5 | 1/10 | 547 | 0.8 | stop |
| two_ints_to_int #38 | 18 | 18 | 13 | 18 | 8 | 1/10 | 385 | 0.5 | stop |
| str_to_str #38 | 19 | 19 | 19 | 19 | 11 | 1/10 | 433 | 0.6 | stop |
| list_to_int #38 | 20 | 18 | 12 | 17 | 4 | 2/10 | 526 | 0.7 | stop |
| two_bools_to_bool #38 | 18 | 18 | 18 | 12 | 12 | 5/7 | 383 | 0.5 | stop |
| int_to_int #39 | 20 | 19 | 19 | 14 | 7 | 1/10 | 348 | 0.5 | stop |
| two_ints_to_int #39 | 20 | 16 | 11 | 16 | 6 | 0/10 | 540 | 0.7 | stop |
| str_to_str #39 | 18 | 16 | 16 | 16 | 13 | 0/10 | 391 | 0.5 | stop |
| list_to_int #39 | 19 | 18 | 15 | 15 | 6 | 0/10 | 456 | 0.6 | stop |
| two_bools_to_bool #39 | 20 | 20 | 20 | 12 | 12 | 6/7 | 614 | 0.8 | stop |
| int_to_int #40 | 20 | 20 | 20 | 18 | 6 | 1/10 | 384 | 0.5 | stop |
| two_ints_to_int #40 | 18 | 18 | 13 | 18 | 7 | 0/10 | 418 | 0.6 | stop |
| str_to_str #40 | 22 | 21 | 20 | 19 | 10 | 0/10 | 737 | 1.0 | stop |
| list_to_int #40 | 19 | 19 | 12 | 18 | 10 | 1/10 | 335 | 0.5 | stop |
| two_bools_to_bool #40 | 18 | 14 | 13 | 11 | 10 | 6/7 | 410 | 0.6 | stop |
| int_to_int #41 | 19 | 13 | 13 | 13 | 6 | 1/10 | 544 | 0.8 | stop |
| two_ints_to_int #41 | 20 | 20 | 16 | 20 | 7 | 0/10 | 498 | 0.7 | stop |
| str_to_str #41 | 19 | 18 | 16 | 18 | 13 | 0/10 | 361 | 0.5 | stop |
| list_to_int #41 | 20 | 8 | 6 | 8 | 6 | 0/10 | 368 | 0.5 | stop |
| two_bools_to_bool #41 | 17 | 17 | 17 | 10 | 10 | 5/7 | 353 | 0.5 | stop |
| int_to_int #42 | 20 | 19 | 19 | 17 | 7 | 1/10 | 369 | 0.5 | stop |
| two_ints_to_int #42 | 20 | 17 | 13 | 17 | 6 | 0/10 | 604 | 0.8 | stop |
| str_to_str #42 | 20 | 17 | 15 | 17 | 6 | 1/10 | 279 | 0.4 | stop |
| list_to_int #42 | 20 | 14 | 9 | 14 | 8 | 1/10 | 724 | 1.0 | stop |
| two_bools_to_bool #42 | 20 | 19 | 19 | 10 | 10 | 5/7 | 480 | 0.6 | stop |
| int_to_int #43 | 19 | 17 | 17 | 17 | 4 | 1/10 | 516 | 0.7 | stop |
| two_ints_to_int #43 | 18 | 16 | 9 | 15 | 3 | 0/10 | 359 | 0.5 | stop |
| str_to_str #43 | 20 | 20 | 20 | 20 | 13 | 1/10 | 515 | 0.7 | stop |
| list_to_int #43 | 19 | 14 | 8 | 14 | 7 | 1/10 | 559 | 0.8 | stop |
| two_bools_to_bool #43 | 18 | 18 | 18 | 11 | 11 | 7/7 | 424 | 0.6 | stop |
| int_to_int #44 | 18 | 16 | 13 | 16 | 5 | 1/10 | 417 | 0.6 | stop |
| two_ints_to_int #44 | 18 | 13 | 8 | 13 | 5 | 0/10 | 368 | 0.5 | stop |
| str_to_str #44 | 17 | 13 | 13 | 13 | 11 | 0/10 | 339 | 0.5 | stop |
| list_to_int #44 | 18 | 11 | 8 | 11 | 7 | 0/10 | 408 | 0.6 | stop |
| two_bools_to_bool #44 | 18 | 18 | 18 | 11 | 11 | 7/7 | 453 | 0.6 | stop |
| int_to_int #45 | 20 | 20 | 18 | 17 | 7 | 1/10 | 358 | 0.5 | stop |
| two_ints_to_int #45 | 17 | 13 | 8 | 13 | 3 | 0/10 | 333 | 0.4 | stop |
| str_to_str #45 | 20 | 18 | 18 | 18 | 12 | 1/10 | 343 | 0.5 | stop |
| list_to_int #45 | 21 | 16 | 9 | 16 | 6 | 1/10 | 645 | 0.9 | stop |
| two_bools_to_bool #45 | 20 | 20 | 20 | 12 | 12 | 7/7 | 438 | 0.6 | stop |
| int_to_int #46 | 20 | 19 | 18 | 18 | 5 | 1/10 | 363 | 0.5 | stop |
| two_ints_to_int #46 | 19 | 19 | 18 | 19 | 8 | 0/10 | 463 | 0.7 | stop |
| str_to_str #46 | 18 | 18 | 18 | 18 | 13 | 0/10 | 355 | 0.5 | stop |
| list_to_int #46 | 19 | 12 | 8 | 11 | 5 | 1/10 | 528 | 0.7 | stop |
| two_bools_to_bool #46 | 19 | 19 | 19 | 12 | 12 | 6/7 | 467 | 0.6 | stop |
| int_to_int #47 | 20 | 18 | 17 | 18 | 3 | 1/10 | 510 | 0.7 | stop |
| two_ints_to_int #47 | 18 | 18 | 15 | 18 | 7 | 0/10 | 401 | 0.7 | stop |
| str_to_str #47 | 18 | 11 | 11 | 11 | 9 | 0/10 | 525 | 0.9 | stop |
| list_to_int #47 | 20 | 20 | 18 | 17 | 8 | 0/10 | 482 | 0.8 | stop |
| two_bools_to_bool #47 | 19 | 17 | 15 | 9 | 7 | 4/7 | 476 | 0.8 | stop |
| int_to_int #48 | 17 | 10 | 9 | 10 | 4 | 1/10 | 357 | 0.5 | stop |
| two_ints_to_int #48 | 20 | 16 | 12 | 15 | 6 | 1/10 | 476 | 0.7 | stop |
| str_to_str #48 | 17 | 17 | 17 | 17 | 8 | 0/10 | 391 | 0.5 | stop |
| list_to_int #48 | 21 | 16 | 12 | 16 | 6 | 0/10 | 762 | 1.1 | stop |
| two_bools_to_bool #48 | 16 | 10 | 10 | 7 | 7 | 5/7 | 483 | 0.7 | stop |
| int_to_int #49 | 19 | 18 | 16 | 15 | 5 | 1/10 | 383 | 0.5 | stop |
| two_ints_to_int #49 | 17 | 17 | 14 | 16 | 5 | 0/10 | 388 | 0.6 | stop |
| str_to_str #49 | 18 | 13 | 12 | 13 | 11 | 1/10 | 399 | 0.6 | stop |
| list_to_int #49 | 20 | 17 | 15 | 15 | 10 | 2/10 | 511 | 0.7 | stop |
| two_bools_to_bool #49 | 20 | 20 | 20 | 13 | 13 | 7/7 | 431 | 0.6 | stop |

## int_to_int

148 distinct functions; 0 in all 50 lists.

| In lists | Times written | Names used |
|---|---|---|
| 49 | 52 | `square`, `f5`, `f6`, `square_number` |
| 47 | 53 | `add_one`, `increment`, `f1`, `inc` |
| 45 | 65 | `double`, `multiply_by_two`, `f2`, `f3` |
| 43 | 43 | `absolute_value`, `absolute`, `abs_value`, `f8` |
| 42 | 46 | `subtract_one`, `decrement`, `f2`, `dec` |
| 39 | 56 | `divide_by_two`, `halve`, `f4`, `func4` |
| 38 | 40 | `negate`, `f7`, `f9`, `f6` |
| 34 | 34 | `cube`, `func19`, `cube_number`, `f15` |
| 28 | 35 | `is_odd`, `is_even`, `f9`, `f5` |
| 18 | 18 | `power_of_two`, `power_two`, `power_2`, `exponential_fifteen` |
| 16 | 16 | `bitwise_not`, `f12`, `f14`, `f10` |
| 15 | 15 | `bitwise_or`, `f10`, `f11`, `f16` |

## two_ints_to_int

125 distinct functions; 3 in all 50 lists.

| In lists | Times written | Names used |
|---|---|---|
| 50 | 52 | `add`, `f1`, `func1`, `a_plus_b` |
| 50 | 51 | `subtract`, `f2`, `func2`, `a_minus_b` |
| 50 | 50 | `multiply`, `f3`, `func3`, `a_times_b` |
| 46 | 48 | `bitwise_and`, `and_operation`, `a_and_b`, `and_bitwise` |
| 46 | 47 | `bitwise_or`, `or_operation`, `a_or_b`, `or_bitwise` |
| 46 | 47 | `bitwise_xor`, `xor_operation`, `a_xor_b`, `xor_bitwise` |
| 44 | 44 | `power`, `f6`, `exponentiate`, `func6` |
| 43 | 44 | `modulo`, `mod`, `modulus`, `remainder` |
| 41 | 43 | `max_value`, `max_of_two`, `maximum`, `func8` |
| 41 | 41 | `min_value`, `min_of_two`, `minimum`, `min_val` |
| 34 | 34 | `right_shift`, `bitwise_right_shift`, `shift_right`, `a_right_b` |
| 34 | 34 | `left_shift`, `bitwise_left_shift`, `shift_left`, `a_left_b` |

## str_to_str

234 distinct functions; 1 in all 50 lists.

| In lists | Times written | Names used |
|---|---|---|
| 50 | 52 | `reverse_text`, `reverse_string`, `reverse`, `function4` |
| 49 | 49 | `capitalize_text`, `to_uppercase`, `upper_text`, `uppercase_text` |
| 48 | 48 | `lowercase_text`, `to_lowercase`, `lower_text`, `function2` |
| 31 | 31 | `capitalize_text`, `capitalize_string`, `capitalize`, `capitalize_first` |
| 28 | 28 | `swap_case`, `swapcase_text`, `swap_case_text`, `swapcase_string` |
| 25 | 26 | `add_spaces`, `add_space`, `insert_space`, `add_whitespace` |
| 25 | 25 | `remove_spaces`, `remove_whitespace`, `remove_space`, `f5` |
| 23 | 24 | `strip_text`, `trim_text`, `func5`, `strip_whitespace` |
| 23 | 24 | `reverse_words`, `reverse_words_text`, `reverse_sentence`, `reverse_characters` |
| 22 | 22 | `repeat_text`, `double_text`, `duplicate_text`, `f10` |
| 21 | 21 | `title_text`, `title_case_text`, `title_case`, `titlecase_text` |
| 19 | 19 | `count_vowels`, `count_vowels_text`, `number_of_vowels` |

## list_to_int

168 distinct functions; 1 in all 50 lists.

| In lists | Times written | Names used |
|---|---|---|
| 50 | 66 | `sum_items`, `sum_of_items`, `reverse_items`, `func1` |
| 48 | 50 | `min_item`, `min_list`, `func3`, `min_of_items` |
| 48 | 50 | `max_item`, `max_list`, `func2`, `max_of_items` |
| 33 | 39 | `count_items`, `length_items`, `func4`, `count_of_items` |
| 30 | 31 | `sum_of_squares`, `sum_squares`, `sum_of_squares_items`, `square_each_item` |
| 30 | 30 | `product_items`, `product_list`, `product_of_items`, `product_of_elements` |
| 26 | 28 | `count_odd_items`, `count_odds`, `count_odd`, `func6` |
| 25 | 26 | `count_even_items`, `count_evens`, `count_even`, `func5` |
| 25 | 25 | `average_item`, `average_items`, `average_of_items`, `avg_item` |
| 23 | 23 | `sum_even_items`, `sum_of_evens`, `sum_of_even_items`, `sum_of_even` |
| 23 | 23 | `sum_odd_items`, `sum_of_odds`, `sum_of_odd_items`, `sum_of_odd` |
| 19 | 19 | `count_negative`, `count_negative_items`, `count_negatives`, `func12` |

## two_bools_to_bool

25 distinct functions; 2 in all 50 lists.

| In lists | Times written | Names used |
|---|---|---|
| 50 | 92 | `or_func`, `f2`, `f_or`, `or_operation` |
| 50 | 79 | `and_func`, `f1`, `f_and`, `and_operation` |
| 49 | 98 | `nor_func`, `nor`, `not_func`, `nor_operation` |
| 47 | 102 | `xor_func`, `xor`, `xor_operation`, `f14` |
| 45 | 71 | `nand_func`, `nand`, `nand_operation`, `not_and_func` |
| 42 | 86 | `xnor_func`, `xnor`, `f15`, `equal_func` |
| 40 | 69 | `implies`, `implication`, `imp_func`, `implies_func` |
| 31 | 41 | `f4`, `and_not_func`, `a_and_not_b`, `f13` |
| 30 | 49 | `f14`, `f3`, `f9`, `Kerry` |
| 23 | 32 | `or_not_func`, `f7`, `f16`, `b_implies_a` |
| 20 | 28 | `f_not`, `f3`, `inverter`, `not_func_a` |
| 15 | 26 | `f18`, `f10`, `implies_false`, `and_not_a` |
