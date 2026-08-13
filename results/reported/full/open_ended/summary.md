# TCFM Evaluation Summary

Samples: 123225

All rows are reported per training seed. Use `mean_over_seeds.csv` and `hierarchical_paired_vs_base.csv` for multi-seed claims.

## Core Scalar Metrics

| method | split | training_seed | metric | n | mean | ci95_low | ci95_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | test_clean | 0 | generation_collapse | 2577 | 0.0221187 | 0.0166861 | 0.0279395 |
| base | test_clean | 0 | silence_ratio | 2577 | 0.353219 | 0.346916 | 0.359699 |
| base | test_clean | 0 | speaker_1p0s_final_minus_initial | 2577 | -0.0440216 | -0.0502515 | -0.0379341 |
| base | test_clean | 0 | speaker_1p0s_slope | 2577 | -0.00948409 | -0.010843 | -0.00807784 |
| base | test_clean | 0 | speaker_similarity | 2577 | 0.913921 | 0.912275 | 0.915595 |
| base | test_clean | 0 | word_substitution_rate | 2577 | 0.713386 | 0.705383 | 0.721967 |
| base | test_clean | 0 | word_deletion_rate | 2577 | 0.227081 | 0.219358 | 0.234979 |
| base | test_clean | 0 | word_insertion_rate | 2577 | 0.126724 | 0.0953529 | 0.161995 |
| base | test_clean | 0 | genppl | 2567 | 1080.88 | 902.724 | 1291.2 |
| base | test_clean | 0 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.76366 | 7.53414 | 7.98425 |
| base | test_clean | 0 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.101756 | 0.0984816 | 0.105152 |
| base | test_clean | 0 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.43766 | 1.39577 | 1.48067 |
| base | test_other | 0 | generation_collapse | 2352 | 0.0471939 | 0.0391156 | 0.0556973 |
| base | test_other | 0 | silence_ratio | 2352 | 0.392747 | 0.385595 | 0.399911 |
| base | test_other | 0 | speaker_1p0s_final_minus_initial | 2352 | -0.0576673 | -0.0660356 | -0.0497257 |
| base | test_other | 0 | speaker_1p0s_slope | 2352 | -0.0127256 | -0.014527 | -0.0108555 |
| base | test_other | 0 | speaker_similarity | 2352 | 0.904477 | 0.901781 | 0.906884 |
| base | test_other | 0 | word_substitution_rate | 2352 | 0.676678 | 0.667426 | 0.685717 |
| base | test_other | 0 | word_deletion_rate | 2352 | 0.273011 | 0.264097 | 0.282009 |
| base | test_other | 0 | word_insertion_rate | 2352 | 0.0767635 | 0.0553225 | 0.100936 |
| base | test_other | 0 | genppl | 2341 | 2357.88 | 1366.83 | 3725.81 |
| base | test_other | 0 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.40363 | 9.12583 | 9.6822 |
| base | test_other | 0 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.111348 | 0.107906 | 0.115206 |
| base | test_other | 0 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.56021 | 1.5142 | 1.61052 |
| cfm_full_flowhead | test_clean | 42 | generation_collapse | 2577 | 0.0143578 | 0.0100893 | 0.0190144 |
| cfm_full_flowhead | test_clean | 42 | silence_ratio | 2577 | 0.349304 | 0.34348 | 0.355347 |
| cfm_full_flowhead | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.0460384 | -0.0521376 | -0.0402109 |
| cfm_full_flowhead | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.0102159 | -0.0116679 | -0.00891035 |
| cfm_full_flowhead | test_clean | 42 | speaker_similarity | 2577 | 0.911201 | 0.909388 | 0.912938 |
| cfm_full_flowhead | test_clean | 42 | word_substitution_rate | 2577 | 0.714556 | 0.706027 | 0.722652 |
| cfm_full_flowhead | test_clean | 42 | word_deletion_rate | 2577 | 0.228265 | 0.220231 | 0.236089 |
| cfm_full_flowhead | test_clean | 42 | word_insertion_rate | 2577 | 0.138848 | 0.103702 | 0.179492 |
| cfm_full_flowhead | test_clean | 42 | genppl | 2571 | 1267.37 | 926.243 | 1848.89 |
| cfm_full_flowhead | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.68763 | 7.45 | 7.93118 |
| cfm_full_flowhead | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.100892 | 0.0977845 | 0.10407 |
| cfm_full_flowhead | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.41367 | 1.37159 | 1.45718 |
| cfm_full_flowhead | test_clean | 1234 | generation_collapse | 2577 | 0.0151339 | 0.0104773 | 0.0197905 |
| cfm_full_flowhead | test_clean | 1234 | silence_ratio | 2577 | 0.344832 | 0.33935 | 0.350224 |
| cfm_full_flowhead | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.0344886 | -0.0403846 | -0.0284028 |
| cfm_full_flowhead | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.00766382 | -0.00898458 | -0.00641316 |
| cfm_full_flowhead | test_clean | 1234 | speaker_similarity | 2577 | 0.914725 | 0.913075 | 0.916199 |
| cfm_full_flowhead | test_clean | 1234 | word_substitution_rate | 2577 | 0.722083 | 0.713688 | 0.730274 |
| cfm_full_flowhead | test_clean | 1234 | word_deletion_rate | 2577 | 0.216603 | 0.208906 | 0.224525 |
| cfm_full_flowhead | test_clean | 1234 | word_insertion_rate | 2577 | 0.14334 | 0.104818 | 0.182873 |
| cfm_full_flowhead | test_clean | 1234 | genppl | 2570 | 1154.31 | 938.824 | 1409.44 |
| cfm_full_flowhead | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.76601 | 7.53404 | 8.00124 |
| cfm_full_flowhead | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.101467 | 0.0982367 | 0.104887 |
| cfm_full_flowhead | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.432 | 1.39007 | 1.4723 |
| cfm_full_flowhead | test_clean | 2026 | generation_collapse | 2577 | 0.016298 | 0.0116414 | 0.0213426 |
| cfm_full_flowhead | test_clean | 2026 | silence_ratio | 2577 | 0.331887 | 0.325974 | 0.337443 |
| cfm_full_flowhead | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.038572 | -0.0447009 | -0.0328415 |
| cfm_full_flowhead | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00832282 | -0.0097119 | -0.00693735 |
| cfm_full_flowhead | test_clean | 2026 | speaker_similarity | 2577 | 0.912536 | 0.910846 | 0.914148 |
| cfm_full_flowhead | test_clean | 2026 | word_substitution_rate | 2577 | 0.746553 | 0.737654 | 0.75469 |
| cfm_full_flowhead | test_clean | 2026 | word_deletion_rate | 2577 | 0.190586 | 0.182831 | 0.19844 |
| cfm_full_flowhead | test_clean | 2026 | word_insertion_rate | 2577 | 0.159159 | 0.12388 | 0.198399 |
| cfm_full_flowhead | test_clean | 2026 | genppl | 2568 | 1163.56 | 760.125 | 1852.14 |
| cfm_full_flowhead | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.85974 | 7.62337 | 8.10609 |
| cfm_full_flowhead | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103166 | 0.0999222 | 0.106404 |
| cfm_full_flowhead | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.4113 | 1.36947 | 1.45329 |
| cfm_full_flowhead | test_other | 42 | generation_collapse | 2352 | 0.0301871 | 0.0238095 | 0.037415 |
| cfm_full_flowhead | test_other | 42 | silence_ratio | 2352 | 0.383145 | 0.376395 | 0.389595 |
| cfm_full_flowhead | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0730997 | -0.0818373 | -0.0646334 |
| cfm_full_flowhead | test_other | 42 | speaker_1p0s_slope | 2352 | -0.0168595 | -0.0188276 | -0.0149388 |
| cfm_full_flowhead | test_other | 42 | speaker_similarity | 2352 | 0.89876 | 0.89588 | 0.901476 |
| cfm_full_flowhead | test_other | 42 | word_substitution_rate | 2352 | 0.663506 | 0.653615 | 0.673458 |
| cfm_full_flowhead | test_other | 42 | word_deletion_rate | 2352 | 0.287856 | 0.279084 | 0.297394 |
| cfm_full_flowhead | test_other | 42 | word_insertion_rate | 2352 | 0.0641832 | 0.0449207 | 0.0865694 |
| cfm_full_flowhead | test_other | 42 | genppl | 2327 | 1294.77 | 1054.38 | 1581.99 |
| cfm_full_flowhead | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.27504 | 8.99531 | 9.55475 |
| cfm_full_flowhead | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112253 | 0.108828 | 0.116129 |
| cfm_full_flowhead | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.60703 | 1.55275 | 1.65877 |
| cfm_full_flowhead | test_other | 1234 | generation_collapse | 2352 | 0.0357143 | 0.0289116 | 0.0433673 |
| cfm_full_flowhead | test_other | 1234 | silence_ratio | 2352 | 0.381945 | 0.3754 | 0.388504 |
| cfm_full_flowhead | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0559643 | -0.0644186 | -0.0479349 |
| cfm_full_flowhead | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0121304 | -0.0138565 | -0.010274 |
| cfm_full_flowhead | test_other | 1234 | speaker_similarity | 2352 | 0.90562 | 0.903017 | 0.908103 |
| cfm_full_flowhead | test_other | 1234 | word_substitution_rate | 2352 | 0.680095 | 0.671044 | 0.68939 |
| cfm_full_flowhead | test_other | 1234 | word_deletion_rate | 2352 | 0.26761 | 0.25879 | 0.276917 |
| cfm_full_flowhead | test_other | 1234 | word_insertion_rate | 2352 | 0.0687922 | 0.0519572 | 0.0891535 |
| cfm_full_flowhead | test_other | 1234 | genppl | 2333 | 1321.47 | 1076.39 | 1602.4 |
| cfm_full_flowhead | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.40703 | 9.13702 | 9.69666 |
| cfm_full_flowhead | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.113263 | 0.109497 | 0.117195 |
| cfm_full_flowhead | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.61708 | 1.56597 | 1.66805 |
| cfm_full_flowhead | test_other | 2026 | generation_collapse | 2352 | 0.0314626 | 0.0242347 | 0.0391156 |
| cfm_full_flowhead | test_other | 2026 | silence_ratio | 2352 | 0.354141 | 0.346841 | 0.361454 |
| cfm_full_flowhead | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0477133 | -0.0556314 | -0.0402474 |
| cfm_full_flowhead | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.0107117 | -0.012493 | -0.00892032 |
| cfm_full_flowhead | test_other | 2026 | speaker_similarity | 2352 | 0.902299 | 0.89949 | 0.904974 |
| cfm_full_flowhead | test_other | 2026 | word_substitution_rate | 2352 | 0.723319 | 0.714086 | 0.732497 |
| cfm_full_flowhead | test_other | 2026 | word_deletion_rate | 2352 | 0.22456 | 0.21545 | 0.233537 |
| cfm_full_flowhead | test_other | 2026 | word_insertion_rate | 2352 | 0.0922777 | 0.0706743 | 0.119734 |
| cfm_full_flowhead | test_other | 2026 | genppl | 2335 | 1302.34 | 917.169 | 1815.48 |
| cfm_full_flowhead | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.46423 | 9.1966 | 9.73775 |
| cfm_full_flowhead | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112523 | 0.108647 | 0.116263 |
| cfm_full_flowhead | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.48161 | 1.43106 | 1.53319 |
| tcfm_adapter | test_clean | 42 | generation_collapse | 2577 | 0.0139697 | 0.0097012 | 0.0190144 |
| tcfm_adapter | test_clean | 42 | silence_ratio | 2577 | 0.339387 | 0.333496 | 0.345614 |
| tcfm_adapter | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.038614 | -0.044167 | -0.0328499 |
| tcfm_adapter | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.00806165 | -0.00935543 | -0.00672583 |
| tcfm_adapter | test_clean | 42 | speaker_similarity | 2577 | 0.915821 | 0.914172 | 0.917472 |
| tcfm_adapter | test_clean | 42 | word_substitution_rate | 2577 | 0.732182 | 0.7241 | 0.740211 |
| tcfm_adapter | test_clean | 42 | word_deletion_rate | 2577 | 0.207245 | 0.199881 | 0.215055 |
| tcfm_adapter | test_clean | 42 | word_insertion_rate | 2577 | 0.156288 | 0.120547 | 0.196217 |
| tcfm_adapter | test_clean | 42 | genppl | 2566 | 1067.3 | 765.536 | 1515.84 |
| tcfm_adapter | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.73591 | 7.51268 | 7.98455 |
| tcfm_adapter | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103003 | 0.0999541 | 0.106477 |
| tcfm_adapter | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.44015 | 1.39797 | 1.4838 |
| tcfm_adapter | test_clean | 1234 | generation_collapse | 2577 | 0.0151339 | 0.0104773 | 0.0201785 |
| tcfm_adapter | test_clean | 1234 | silence_ratio | 2577 | 0.337704 | 0.331868 | 0.343414 |
| tcfm_adapter | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.03397 | -0.0399707 | -0.0282415 |
| tcfm_adapter | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.00737362 | -0.0086764 | -0.0060584 |
| tcfm_adapter | test_clean | 1234 | speaker_similarity | 2577 | 0.916648 | 0.914966 | 0.918281 |
| tcfm_adapter | test_clean | 1234 | word_substitution_rate | 2577 | 0.732007 | 0.72389 | 0.74023 |
| tcfm_adapter | test_clean | 1234 | word_deletion_rate | 2577 | 0.209215 | 0.201593 | 0.216974 |
| tcfm_adapter | test_clean | 1234 | word_insertion_rate | 2577 | 0.150774 | 0.112772 | 0.194429 |
| tcfm_adapter | test_clean | 1234 | genppl | 2567 | 839.402 | 740.939 | 955.775 |
| tcfm_adapter | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.71912 | 7.49045 | 7.95045 |
| tcfm_adapter | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.101253 | 0.0978757 | 0.104305 |
| tcfm_adapter | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.38965 | 1.34837 | 1.43238 |
| tcfm_adapter | test_clean | 2026 | generation_collapse | 2577 | 0.0124175 | 0.00853706 | 0.0170741 |
| tcfm_adapter | test_clean | 2026 | silence_ratio | 2577 | 0.34201 | 0.336006 | 0.347743 |
| tcfm_adapter | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.0341754 | -0.04039 | -0.0282066 |
| tcfm_adapter | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00719507 | -0.00852853 | -0.00583102 |
| tcfm_adapter | test_clean | 2026 | speaker_similarity | 2577 | 0.916914 | 0.915298 | 0.918443 |
| tcfm_adapter | test_clean | 2026 | word_substitution_rate | 2577 | 0.736918 | 0.728489 | 0.744641 |
| tcfm_adapter | test_clean | 2026 | word_deletion_rate | 2577 | 0.202374 | 0.194551 | 0.209945 |
| tcfm_adapter | test_clean | 2026 | word_insertion_rate | 2577 | 0.153795 | 0.11669 | 0.197325 |
| tcfm_adapter | test_clean | 2026 | genppl | 2572 | 983.857 | 759.874 | 1320.96 |
| tcfm_adapter | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.73606 | 7.50047 | 7.98014 |
| tcfm_adapter | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.10076 | 0.0976666 | 0.104141 |
| tcfm_adapter | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.42555 | 1.38611 | 1.46836 |
| tcfm_adapter | test_other | 42 | generation_collapse | 2352 | 0.0386905 | 0.0310374 | 0.0467687 |
| tcfm_adapter | test_other | 42 | silence_ratio | 2352 | 0.375423 | 0.368951 | 0.381825 |
| tcfm_adapter | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0455666 | -0.0533834 | -0.0381064 |
| tcfm_adapter | test_other | 42 | speaker_1p0s_slope | 2352 | -0.00980422 | -0.0115279 | -0.00815154 |
| tcfm_adapter | test_other | 42 | speaker_similarity | 2352 | 0.908919 | 0.906758 | 0.91103 |
| tcfm_adapter | test_other | 42 | word_substitution_rate | 2352 | 0.695726 | 0.686838 | 0.704498 |
| tcfm_adapter | test_other | 42 | word_deletion_rate | 2352 | 0.251211 | 0.242568 | 0.259702 |
| tcfm_adapter | test_other | 42 | word_insertion_rate | 2352 | 0.0770649 | 0.0590248 | 0.0983753 |
| tcfm_adapter | test_other | 42 | genppl | 2349 | 1396.7 | 986.397 | 1903.44 |
| tcfm_adapter | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.3227 | 9.04412 | 9.60665 |
| tcfm_adapter | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112908 | 0.109273 | 0.116728 |
| tcfm_adapter | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.48962 | 1.44356 | 1.53696 |
| tcfm_adapter | test_other | 1234 | generation_collapse | 2352 | 0.0310374 | 0.0238095 | 0.0378401 |
| tcfm_adapter | test_other | 1234 | silence_ratio | 2352 | 0.376299 | 0.369835 | 0.382915 |
| tcfm_adapter | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0502646 | -0.0579463 | -0.0425088 |
| tcfm_adapter | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0102887 | -0.0120915 | -0.00857824 |
| tcfm_adapter | test_other | 1234 | speaker_similarity | 2352 | 0.908204 | 0.905808 | 0.91058 |
| tcfm_adapter | test_other | 1234 | word_substitution_rate | 2352 | 0.698177 | 0.689105 | 0.706848 |
| tcfm_adapter | test_other | 1234 | word_deletion_rate | 2352 | 0.249654 | 0.240669 | 0.25822 |
| tcfm_adapter | test_other | 1234 | word_insertion_rate | 2352 | 0.0841089 | 0.0633748 | 0.110664 |
| tcfm_adapter | test_other | 1234 | genppl | 2341 | 1522.39 | 1087.23 | 2035.81 |
| tcfm_adapter | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.30856 | 9.04129 | 9.59839 |
| tcfm_adapter | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.111608 | 0.108043 | 0.115342 |
| tcfm_adapter | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.50883 | 1.4601 | 1.55963 |
| tcfm_adapter | test_other | 2026 | generation_collapse | 2352 | 0.0306122 | 0.0238095 | 0.0378401 |
| tcfm_adapter | test_other | 2026 | silence_ratio | 2352 | 0.3757 | 0.369252 | 0.382266 |
| tcfm_adapter | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0462477 | -0.0537947 | -0.0386137 |
| tcfm_adapter | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.0100669 | -0.0117756 | -0.00836064 |
| tcfm_adapter | test_other | 2026 | speaker_similarity | 2352 | 0.909126 | 0.906758 | 0.911359 |
| tcfm_adapter | test_other | 2026 | word_substitution_rate | 2352 | 0.704617 | 0.695637 | 0.713903 |
| tcfm_adapter | test_other | 2026 | word_deletion_rate | 2352 | 0.244732 | 0.236306 | 0.253192 |
| tcfm_adapter | test_other | 2026 | word_insertion_rate | 2352 | 0.103506 | 0.0687856 | 0.152973 |
| tcfm_adapter | test_other | 2026 | genppl | 2335 | 944.994 | 782.798 | 1166.81 |
| tcfm_adapter | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.36369 | 9.08526 | 9.64164 |
| tcfm_adapter | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112872 | 0.109133 | 0.116581 |
| tcfm_adapter | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.50037 | 1.45266 | 1.54612 |
| tcfm_full_flowhead | test_clean | 42 | generation_collapse | 2577 | 0.0182383 | 0.0131936 | 0.0232829 |
| tcfm_full_flowhead | test_clean | 42 | silence_ratio | 2577 | 0.348076 | 0.342415 | 0.353826 |
| tcfm_full_flowhead | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.0449047 | -0.0505289 | -0.038651 |
| tcfm_full_flowhead | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.0106908 | -0.0120807 | -0.00932979 |
| tcfm_full_flowhead | test_clean | 42 | speaker_similarity | 2577 | 0.91203 | 0.91022 | 0.913813 |
| tcfm_full_flowhead | test_clean | 42 | word_substitution_rate | 2577 | 0.723151 | 0.715181 | 0.731134 |
| tcfm_full_flowhead | test_clean | 42 | word_deletion_rate | 2577 | 0.218017 | 0.210332 | 0.225355 |
| tcfm_full_flowhead | test_clean | 42 | word_insertion_rate | 2577 | 0.130844 | 0.0993321 | 0.166403 |
| tcfm_full_flowhead | test_clean | 42 | genppl | 2573 | 985.662 | 858.734 | 1131.02 |
| tcfm_full_flowhead | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.65464 | 7.41954 | 7.88094 |
| tcfm_full_flowhead | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.100493 | 0.0975745 | 0.103586 |
| tcfm_full_flowhead | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.41076 | 1.37076 | 1.45281 |
| tcfm_full_flowhead | test_clean | 1234 | generation_collapse | 2577 | 0.0147458 | 0.0100893 | 0.0194024 |
| tcfm_full_flowhead | test_clean | 1234 | silence_ratio | 2577 | 0.341876 | 0.336156 | 0.347254 |
| tcfm_full_flowhead | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.0361779 | -0.0423862 | -0.0302309 |
| tcfm_full_flowhead | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.00730761 | -0.00863318 | -0.00595537 |
| tcfm_full_flowhead | test_clean | 1234 | speaker_similarity | 2577 | 0.915329 | 0.913806 | 0.916981 |
| tcfm_full_flowhead | test_clean | 1234 | word_substitution_rate | 2577 | 0.723447 | 0.715235 | 0.731674 |
| tcfm_full_flowhead | test_clean | 1234 | word_deletion_rate | 2577 | 0.215816 | 0.207997 | 0.22367 |
| tcfm_full_flowhead | test_clean | 1234 | word_insertion_rate | 2577 | 0.223616 | 0.107623 | 0.421051 |
| tcfm_full_flowhead | test_clean | 1234 | genppl | 2566 | 1491.03 | 961.99 | 2395.28 |
| tcfm_full_flowhead | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.77437 | 7.53463 | 8.01194 |
| tcfm_full_flowhead | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103367 | 0.100194 | 0.106741 |
| tcfm_full_flowhead | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.4048 | 1.3651 | 1.44711 |
| tcfm_full_flowhead | test_clean | 2026 | generation_collapse | 2577 | 0.0100893 | 0.00659682 | 0.0139697 |
| tcfm_full_flowhead | test_clean | 2026 | silence_ratio | 2577 | 0.325088 | 0.319265 | 0.330744 |
| tcfm_full_flowhead | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.0357109 | -0.0413785 | -0.030063 |
| tcfm_full_flowhead | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00847245 | -0.00976704 | -0.00714861 |
| tcfm_full_flowhead | test_clean | 2026 | speaker_similarity | 2577 | 0.913745 | 0.912124 | 0.915339 |
| tcfm_full_flowhead | test_clean | 2026 | word_substitution_rate | 2577 | 0.755372 | 0.74783 | 0.762842 |
| tcfm_full_flowhead | test_clean | 2026 | word_deletion_rate | 2577 | 0.18216 | 0.174286 | 0.189654 |
| tcfm_full_flowhead | test_clean | 2026 | word_insertion_rate | 2577 | 0.164836 | 0.129928 | 0.202513 |
| tcfm_full_flowhead | test_clean | 2026 | genppl | 2568 | 970.055 | 643.164 | 1422.4 |
| tcfm_full_flowhead | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.89027 | 7.65006 | 8.11793 |
| tcfm_full_flowhead | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.102164 | 0.0988932 | 0.105367 |
| tcfm_full_flowhead | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.38219 | 1.34355 | 1.42343 |
| tcfm_full_flowhead | test_other | 42 | generation_collapse | 2352 | 0.0357143 | 0.0280612 | 0.0433673 |
| tcfm_full_flowhead | test_other | 42 | silence_ratio | 2352 | 0.389764 | 0.382957 | 0.396308 |
| tcfm_full_flowhead | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0643137 | -0.0724548 | -0.0560425 |
| tcfm_full_flowhead | test_other | 42 | speaker_1p0s_slope | 2352 | -0.0139374 | -0.0158465 | -0.0121316 |
| tcfm_full_flowhead | test_other | 42 | speaker_similarity | 2352 | 0.900741 | 0.897765 | 0.90364 |
| tcfm_full_flowhead | test_other | 42 | word_substitution_rate | 2352 | 0.672712 | 0.663713 | 0.681727 |
| tcfm_full_flowhead | test_other | 42 | word_deletion_rate | 2352 | 0.276174 | 0.267384 | 0.285248 |
| tcfm_full_flowhead | test_other | 42 | word_insertion_rate | 2352 | 0.0642504 | 0.0469376 | 0.084125 |
| tcfm_full_flowhead | test_other | 42 | genppl | 2331 | 1150.5 | 957.969 | 1377.7 |
| tcfm_full_flowhead | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.25718 | 8.99352 | 9.54497 |
| tcfm_full_flowhead | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112361 | 0.108525 | 0.116157 |
| tcfm_full_flowhead | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.55043 | 1.49701 | 1.60445 |
| tcfm_full_flowhead | test_other | 1234 | generation_collapse | 2352 | 0.0306122 | 0.0238095 | 0.037415 |
| tcfm_full_flowhead | test_other | 1234 | silence_ratio | 2352 | 0.382078 | 0.375201 | 0.388713 |
| tcfm_full_flowhead | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0535304 | -0.0612906 | -0.0455425 |
| tcfm_full_flowhead | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0114084 | -0.013174 | -0.00965457 |
| tcfm_full_flowhead | test_other | 1234 | speaker_similarity | 2352 | 0.908101 | 0.905818 | 0.910332 |
| tcfm_full_flowhead | test_other | 1234 | word_substitution_rate | 2352 | 0.689359 | 0.680528 | 0.697741 |
| tcfm_full_flowhead | test_other | 1234 | word_deletion_rate | 2352 | 0.258617 | 0.250497 | 0.267145 |
| tcfm_full_flowhead | test_other | 1234 | word_insertion_rate | 2352 | 0.0699186 | 0.0529983 | 0.0889804 |
| tcfm_full_flowhead | test_other | 1234 | genppl | 2336 | 986.389 | 847.677 | 1141.12 |
| tcfm_full_flowhead | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.416 | 9.13314 | 9.69683 |
| tcfm_full_flowhead | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.113157 | 0.109401 | 0.117015 |
| tcfm_full_flowhead | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.53093 | 1.48359 | 1.57873 |
| tcfm_full_flowhead | test_other | 2026 | generation_collapse | 2352 | 0.0263605 | 0.0204082 | 0.0331633 |
| tcfm_full_flowhead | test_other | 2026 | silence_ratio | 2352 | 0.358718 | 0.352068 | 0.365601 |
| tcfm_full_flowhead | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0467336 | -0.0545417 | -0.0387422 |
| tcfm_full_flowhead | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.0103039 | -0.0120818 | -0.00839585 |
| tcfm_full_flowhead | test_other | 2026 | speaker_similarity | 2352 | 0.904091 | 0.901431 | 0.906623 |
| tcfm_full_flowhead | test_other | 2026 | word_substitution_rate | 2352 | 0.723726 | 0.714789 | 0.732556 |
| tcfm_full_flowhead | test_other | 2026 | word_deletion_rate | 2352 | 0.223847 | 0.215782 | 0.232983 |
| tcfm_full_flowhead | test_other | 2026 | word_insertion_rate | 2352 | 0.0868507 | 0.0679027 | 0.110392 |
| tcfm_full_flowhead | test_other | 2026 | genppl | 2339 | 1150.67 | 867.948 | 1509.75 |
| tcfm_full_flowhead | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.51332 | 9.22592 | 9.79313 |
| tcfm_full_flowhead | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.110375 | 0.106856 | 0.113974 |
| tcfm_full_flowhead | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.42356 | 1.37676 | 1.47279 |
| tcfm_full_transformer | test_clean | 42 | generation_collapse | 2577 | 0.0100893 | 0.00620877 | 0.0139697 |
| tcfm_full_transformer | test_clean | 42 | silence_ratio | 2577 | 0.325592 | 0.31999 | 0.331196 |
| tcfm_full_transformer | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.0310537 | -0.0368312 | -0.0252689 |
| tcfm_full_transformer | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.00678842 | -0.00807207 | -0.00555435 |
| tcfm_full_transformer | test_clean | 42 | speaker_similarity | 2577 | 0.91686 | 0.915313 | 0.918379 |
| tcfm_full_transformer | test_clean | 42 | word_substitution_rate | 2577 | 0.73911 | 0.731155 | 0.746864 |
| tcfm_full_transformer | test_clean | 42 | word_deletion_rate | 2577 | 0.202308 | 0.194883 | 0.209877 |
| tcfm_full_transformer | test_clean | 42 | word_insertion_rate | 2577 | 0.156691 | 0.118204 | 0.199027 |
| tcfm_full_transformer | test_clean | 42 | genppl | 2566 | 866.521 | 740.044 | 1039.51 |
| tcfm_full_transformer | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.72056 | 7.48735 | 7.95507 |
| tcfm_full_transformer | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.101996 | 0.0987533 | 0.105144 |
| tcfm_full_transformer | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.44089 | 1.39706 | 1.48574 |
| tcfm_full_transformer | test_clean | 1234 | generation_collapse | 2577 | 0.00814901 | 0.00504463 | 0.0116414 |
| tcfm_full_transformer | test_clean | 1234 | silence_ratio | 2577 | 0.325853 | 0.320115 | 0.331494 |
| tcfm_full_transformer | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.0379293 | -0.0440644 | -0.0318795 |
| tcfm_full_transformer | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.00798487 | -0.0093249 | -0.00663962 |
| tcfm_full_transformer | test_clean | 1234 | speaker_similarity | 2577 | 0.913468 | 0.911656 | 0.915242 |
| tcfm_full_transformer | test_clean | 1234 | word_substitution_rate | 2577 | 0.734041 | 0.725887 | 0.742232 |
| tcfm_full_transformer | test_clean | 1234 | word_deletion_rate | 2577 | 0.206986 | 0.199325 | 0.215256 |
| tcfm_full_transformer | test_clean | 1234 | word_insertion_rate | 2577 | 0.162874 | 0.123091 | 0.205889 |
| tcfm_full_transformer | test_clean | 1234 | genppl | 2560 | 1234.96 | 911.034 | 1733.32 |
| tcfm_full_transformer | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.84423 | 7.61943 | 8.08706 |
| tcfm_full_transformer | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.102538 | 0.0993159 | 0.105771 |
| tcfm_full_transformer | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.4333 | 1.39185 | 1.4772 |
| tcfm_full_transformer | test_clean | 2026 | generation_collapse | 2577 | 0.0100893 | 0.00620877 | 0.0139697 |
| tcfm_full_transformer | test_clean | 2026 | silence_ratio | 2577 | 0.335709 | 0.33019 | 0.341442 |
| tcfm_full_transformer | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.0294922 | -0.0351791 | -0.0239111 |
| tcfm_full_transformer | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00666547 | -0.00793722 | -0.0054077 |
| tcfm_full_transformer | test_clean | 2026 | speaker_similarity | 2577 | 0.916 | 0.914411 | 0.917506 |
| tcfm_full_transformer | test_clean | 2026 | word_substitution_rate | 2577 | 0.751591 | 0.743691 | 0.75915 |
| tcfm_full_transformer | test_clean | 2026 | word_deletion_rate | 2577 | 0.18687 | 0.179319 | 0.194347 |
| tcfm_full_transformer | test_clean | 2026 | word_insertion_rate | 2577 | 0.143532 | 0.110646 | 0.180453 |
| tcfm_full_transformer | test_clean | 2026 | genppl | 2566 | 844.436 | 736.955 | 966.003 |
| tcfm_full_transformer | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.79861 | 7.55987 | 8.03149 |
| tcfm_full_transformer | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.10331 | 0.0998811 | 0.106677 |
| tcfm_full_transformer | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.33236 | 1.291 | 1.37311 |
| tcfm_full_transformer | test_other | 42 | generation_collapse | 2352 | 0.0208333 | 0.0152955 | 0.0267857 |
| tcfm_full_transformer | test_other | 42 | silence_ratio | 2352 | 0.347421 | 0.341209 | 0.353706 |
| tcfm_full_transformer | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0297911 | -0.0373426 | -0.021843 |
| tcfm_full_transformer | test_other | 42 | speaker_1p0s_slope | 2352 | -0.00640847 | -0.00811284 | -0.00474104 |
| tcfm_full_transformer | test_other | 42 | speaker_similarity | 2352 | 0.905686 | 0.902763 | 0.90846 |
| tcfm_full_transformer | test_other | 42 | word_substitution_rate | 2352 | 0.708887 | 0.700422 | 0.717832 |
| tcfm_full_transformer | test_other | 42 | word_deletion_rate | 2352 | 0.240523 | 0.23213 | 0.249778 |
| tcfm_full_transformer | test_other | 42 | word_insertion_rate | 2352 | 0.0723838 | 0.0548174 | 0.0930453 |
| tcfm_full_transformer | test_other | 42 | genppl | 2333 | 1291.3 | 969.324 | 1736.51 |
| tcfm_full_transformer | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.4178 | 9.13904 | 9.69854 |
| tcfm_full_transformer | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112172 | 0.108298 | 0.115938 |
| tcfm_full_transformer | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.53929 | 1.48514 | 1.59298 |
| tcfm_full_transformer | test_other | 1234 | generation_collapse | 2352 | 0.0267857 | 0.0204082 | 0.0335884 |
| tcfm_full_transformer | test_other | 1234 | silence_ratio | 2352 | 0.35136 | 0.344637 | 0.357979 |
| tcfm_full_transformer | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0521414 | -0.0601336 | -0.0443965 |
| tcfm_full_transformer | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0109185 | -0.0125949 | -0.00911944 |
| tcfm_full_transformer | test_other | 1234 | speaker_similarity | 2352 | 0.906068 | 0.903657 | 0.908426 |
| tcfm_full_transformer | test_other | 1234 | word_substitution_rate | 2352 | 0.701619 | 0.692462 | 0.710162 |
| tcfm_full_transformer | test_other | 1234 | word_deletion_rate | 2352 | 0.247979 | 0.239043 | 0.257027 |
| tcfm_full_transformer | test_other | 1234 | word_insertion_rate | 2352 | 0.0709439 | 0.0553509 | 0.0912924 |
| tcfm_full_transformer | test_other | 1234 | genppl | 2344 | 957.177 | 834.532 | 1089.84 |
| tcfm_full_transformer | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.36785 | 9.07309 | 9.65248 |
| tcfm_full_transformer | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112289 | 0.108594 | 0.115933 |
| tcfm_full_transformer | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.52646 | 1.47577 | 1.57395 |
| tcfm_full_transformer | test_other | 2026 | generation_collapse | 2352 | 0.0318878 | 0.025085 | 0.0391156 |
| tcfm_full_transformer | test_other | 2026 | silence_ratio | 2352 | 0.364753 | 0.358432 | 0.371358 |
| tcfm_full_transformer | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0390021 | -0.0466242 | -0.0314859 |
| tcfm_full_transformer | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.00849149 | -0.0101802 | -0.00688466 |
| tcfm_full_transformer | test_other | 2026 | speaker_similarity | 2352 | 0.906892 | 0.9045 | 0.908995 |
| tcfm_full_transformer | test_other | 2026 | word_substitution_rate | 2352 | 0.736384 | 0.727929 | 0.74568 |
| tcfm_full_transformer | test_other | 2026 | word_deletion_rate | 2352 | 0.213764 | 0.205143 | 0.222367 |
| tcfm_full_transformer | test_other | 2026 | word_insertion_rate | 2352 | 0.0826447 | 0.0656891 | 0.103387 |
| tcfm_full_transformer | test_other | 2026 | genppl | 2343 | 893.077 | 745.979 | 1089.47 |
| tcfm_full_transformer | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.43098 | 9.1415 | 9.73225 |
| tcfm_full_transformer | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.11124 | 0.107627 | 0.11494 |
| tcfm_full_transformer | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.37757 | 1.33012 | 1.42337 |
| tcfm_last1 | test_clean | 42 | generation_collapse | 2577 | 0.00582072 | 0.00310438 | 0.00892511 |
| tcfm_last1 | test_clean | 42 | silence_ratio | 2577 | 0.323973 | 0.318582 | 0.329498 |
| tcfm_last1 | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.0278877 | -0.033557 | -0.0223351 |
| tcfm_last1 | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.00581335 | -0.00703244 | -0.00447775 |
| tcfm_last1 | test_clean | 42 | speaker_similarity | 2577 | 0.91625 | 0.914708 | 0.917744 |
| tcfm_last1 | test_clean | 42 | word_substitution_rate | 2577 | 0.737274 | 0.728999 | 0.744971 |
| tcfm_last1 | test_clean | 42 | word_deletion_rate | 2577 | 0.203015 | 0.195331 | 0.210196 |
| tcfm_last1 | test_clean | 42 | word_insertion_rate | 2577 | 0.161087 | 0.12258 | 0.206088 |
| tcfm_last1 | test_clean | 42 | genppl | 2566 | 820.846 | 734.187 | 919.534 |
| tcfm_last1 | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.74829 | 7.51925 | 7.99968 |
| tcfm_last1 | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103181 | 0.10006 | 0.106588 |
| tcfm_last1 | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.42576 | 1.38247 | 1.468 |
| tcfm_last1 | test_clean | 1234 | generation_collapse | 2577 | 0.0104773 | 0.00659682 | 0.0143675 |
| tcfm_last1 | test_clean | 1234 | silence_ratio | 2577 | 0.325843 | 0.320293 | 0.331659 |
| tcfm_last1 | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.0366844 | -0.0428046 | -0.0307252 |
| tcfm_last1 | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.0079897 | -0.00928644 | -0.00666517 |
| tcfm_last1 | test_clean | 1234 | speaker_similarity | 2577 | 0.913693 | 0.911815 | 0.915401 |
| tcfm_last1 | test_clean | 1234 | word_substitution_rate | 2577 | 0.734511 | 0.72608 | 0.742386 |
| tcfm_last1 | test_clean | 1234 | word_deletion_rate | 2577 | 0.205625 | 0.197934 | 0.213669 |
| tcfm_last1 | test_clean | 1234 | word_insertion_rate | 2577 | 0.152202 | 0.114633 | 0.195067 |
| tcfm_last1 | test_clean | 1234 | genppl | 2568 | 1540.32 | 939.719 | 2483.47 |
| tcfm_last1 | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.81638 | 7.58871 | 8.0595 |
| tcfm_last1 | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.102382 | 0.098942 | 0.105552 |
| tcfm_last1 | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.42067 | 1.37712 | 1.46503 |
| tcfm_last1 | test_clean | 2026 | generation_collapse | 2577 | 0.00931315 | 0.00582072 | 0.0131936 |
| tcfm_last1 | test_clean | 2026 | silence_ratio | 2577 | 0.335151 | 0.329763 | 0.340762 |
| tcfm_last1 | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.027731 | -0.0331148 | -0.0221653 |
| tcfm_last1 | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00580532 | -0.00713343 | -0.00442737 |
| tcfm_last1 | test_clean | 2026 | speaker_similarity | 2577 | 0.915702 | 0.914019 | 0.917405 |
| tcfm_last1 | test_clean | 2026 | word_substitution_rate | 2577 | 0.749714 | 0.742023 | 0.757327 |
| tcfm_last1 | test_clean | 2026 | word_deletion_rate | 2577 | 0.188193 | 0.180892 | 0.195074 |
| tcfm_last1 | test_clean | 2026 | word_insertion_rate | 2577 | 0.157231 | 0.121216 | 0.198242 |
| tcfm_last1 | test_clean | 2026 | genppl | 2566 | 847.233 | 719.883 | 989.525 |
| tcfm_last1 | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.80177 | 7.55655 | 8.05263 |
| tcfm_last1 | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.102546 | 0.0993115 | 0.105838 |
| tcfm_last1 | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.32746 | 1.28781 | 1.36707 |
| tcfm_last1 | test_other | 42 | generation_collapse | 2352 | 0.0216837 | 0.0157313 | 0.0276361 |
| tcfm_last1 | test_other | 42 | silence_ratio | 2352 | 0.349293 | 0.342554 | 0.355966 |
| tcfm_last1 | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0337249 | -0.0417398 | -0.0262521 |
| tcfm_last1 | test_other | 42 | speaker_1p0s_slope | 2352 | -0.00797848 | -0.00969646 | -0.00616696 |
| tcfm_last1 | test_other | 42 | speaker_similarity | 2352 | 0.906802 | 0.904073 | 0.909409 |
| tcfm_last1 | test_other | 42 | word_substitution_rate | 2352 | 0.706108 | 0.697134 | 0.714709 |
| tcfm_last1 | test_other | 42 | word_deletion_rate | 2352 | 0.245158 | 0.236133 | 0.253777 |
| tcfm_last1 | test_other | 42 | word_insertion_rate | 2352 | 0.0735479 | 0.0571054 | 0.0944932 |
| tcfm_last1 | test_other | 42 | genppl | 2330 | 1368.98 | 939.182 | 2026.06 |
| tcfm_last1 | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.4249 | 9.15307 | 9.70335 |
| tcfm_last1 | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112478 | 0.108711 | 0.11634 |
| tcfm_last1 | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.57951 | 1.52317 | 1.63919 |
| tcfm_last1 | test_other | 1234 | generation_collapse | 2352 | 0.025085 | 0.0187075 | 0.031048 |
| tcfm_last1 | test_other | 1234 | silence_ratio | 2352 | 0.351829 | 0.344699 | 0.358333 |
| tcfm_last1 | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0454944 | -0.0532932 | -0.0378986 |
| tcfm_last1 | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0101633 | -0.0119436 | -0.00825255 |
| tcfm_last1 | test_other | 1234 | speaker_similarity | 2352 | 0.906318 | 0.904117 | 0.908638 |
| tcfm_last1 | test_other | 1234 | word_substitution_rate | 2352 | 0.695825 | 0.686694 | 0.705223 |
| tcfm_last1 | test_other | 1234 | word_deletion_rate | 2352 | 0.254373 | 0.245665 | 0.263283 |
| tcfm_last1 | test_other | 1234 | word_insertion_rate | 2352 | 0.0774936 | 0.0593049 | 0.0991899 |
| tcfm_last1 | test_other | 1234 | genppl | 2343 | 1330.19 | 1003.83 | 1779.22 |
| tcfm_last1 | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.38069 | 9.09975 | 9.65012 |
| tcfm_last1 | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.111581 | 0.107793 | 0.115541 |
| tcfm_last1 | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.50813 | 1.45904 | 1.55577 |
| tcfm_last1 | test_other | 2026 | generation_collapse | 2352 | 0.0327381 | 0.0255102 | 0.039966 |
| tcfm_last1 | test_other | 2026 | silence_ratio | 2352 | 0.362137 | 0.355378 | 0.368601 |
| tcfm_last1 | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0421856 | -0.0497377 | -0.0342136 |
| tcfm_last1 | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.00915339 | -0.0110304 | -0.00741324 |
| tcfm_last1 | test_other | 2026 | speaker_similarity | 2352 | 0.907744 | 0.905419 | 0.909962 |
| tcfm_last1 | test_other | 2026 | word_substitution_rate | 2352 | 0.733894 | 0.725378 | 0.742066 |
| tcfm_last1 | test_other | 2026 | word_deletion_rate | 2352 | 0.21479 | 0.206393 | 0.222852 |
| tcfm_last1 | test_other | 2026 | word_insertion_rate | 2352 | 0.0904567 | 0.0705709 | 0.113312 |
| tcfm_last1 | test_other | 2026 | genppl | 2341 | 874.62 | 703.883 | 1142.45 |
| tcfm_last1 | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.41122 | 9.12653 | 9.69762 |
| tcfm_last1 | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.113291 | 0.109471 | 0.117096 |
| tcfm_last1 | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.36287 | 1.31847 | 1.40877 |
| tcfm_last2 | test_clean | 42 | generation_collapse | 2577 | 0.00737291 | 0.00426853 | 0.0112534 |
| tcfm_last2 | test_clean | 42 | silence_ratio | 2577 | 0.324835 | 0.319312 | 0.330283 |
| tcfm_last2 | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.0283084 | -0.0337597 | -0.0226131 |
| tcfm_last2 | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.00653731 | -0.00780308 | -0.00533702 |
| tcfm_last2 | test_clean | 42 | speaker_similarity | 2577 | 0.915591 | 0.913969 | 0.917081 |
| tcfm_last2 | test_clean | 42 | word_substitution_rate | 2577 | 0.735518 | 0.726991 | 0.743416 |
| tcfm_last2 | test_clean | 42 | word_deletion_rate | 2577 | 0.204645 | 0.196932 | 0.212364 |
| tcfm_last2 | test_clean | 42 | word_insertion_rate | 2577 | 0.151755 | 0.113156 | 0.193426 |
| tcfm_last2 | test_clean | 42 | genppl | 2567 | 1017.35 | 755.639 | 1406.59 |
| tcfm_last2 | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.73907 | 7.50458 | 7.97599 |
| tcfm_last2 | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.104654 | 0.10134 | 0.107905 |
| tcfm_last2 | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.42072 | 1.37981 | 1.46213 |
| tcfm_last2 | test_clean | 1234 | generation_collapse | 2577 | 0.0104773 | 0.00698487 | 0.0143578 |
| tcfm_last2 | test_clean | 1234 | silence_ratio | 2577 | 0.329162 | 0.32357 | 0.334883 |
| tcfm_last2 | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.0361822 | -0.0420348 | -0.030229 |
| tcfm_last2 | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.00768336 | -0.00904641 | -0.00637758 |
| tcfm_last2 | test_clean | 1234 | speaker_similarity | 2577 | 0.913418 | 0.911595 | 0.915122 |
| tcfm_last2 | test_clean | 1234 | word_substitution_rate | 2577 | 0.727946 | 0.720101 | 0.736441 |
| tcfm_last2 | test_clean | 1234 | word_deletion_rate | 2577 | 0.211953 | 0.203753 | 0.220492 |
| tcfm_last2 | test_clean | 1234 | word_insertion_rate | 2577 | 0.167569 | 0.129081 | 0.211554 |
| tcfm_last2 | test_clean | 1234 | genppl | 2564 | 1024.93 | 878.602 | 1218.17 |
| tcfm_last2 | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.84243 | 7.60714 | 8.0797 |
| tcfm_last2 | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103204 | 0.0997029 | 0.106572 |
| tcfm_last2 | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.4459 | 1.40081 | 1.49071 |
| tcfm_last2 | test_clean | 2026 | generation_collapse | 2577 | 0.0100893 | 0.00620877 | 0.0139794 |
| tcfm_last2 | test_clean | 2026 | silence_ratio | 2577 | 0.338488 | 0.333029 | 0.344315 |
| tcfm_last2 | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.0337567 | -0.0393418 | -0.0278672 |
| tcfm_last2 | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00748031 | -0.0087873 | -0.00621381 |
| tcfm_last2 | test_clean | 2026 | speaker_similarity | 2577 | 0.914885 | 0.913224 | 0.91654 |
| tcfm_last2 | test_clean | 2026 | word_substitution_rate | 2577 | 0.751143 | 0.743241 | 0.758649 |
| tcfm_last2 | test_clean | 2026 | word_deletion_rate | 2577 | 0.186684 | 0.179375 | 0.193842 |
| tcfm_last2 | test_clean | 2026 | word_insertion_rate | 2577 | 0.161164 | 0.122562 | 0.204916 |
| tcfm_last2 | test_clean | 2026 | genppl | 2566 | 780.175 | 691.925 | 876.871 |
| tcfm_last2 | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.77698 | 7.53332 | 8.01083 |
| tcfm_last2 | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.101912 | 0.0986856 | 0.105197 |
| tcfm_last2 | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.3391 | 1.30048 | 1.37704 |
| tcfm_last2 | test_other | 42 | generation_collapse | 2352 | 0.0178571 | 0.0127551 | 0.0233844 |
| tcfm_last2 | test_other | 42 | silence_ratio | 2352 | 0.348342 | 0.341868 | 0.355185 |
| tcfm_last2 | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0297778 | -0.0375715 | -0.0221971 |
| tcfm_last2 | test_other | 42 | speaker_1p0s_slope | 2352 | -0.00589934 | -0.00769833 | -0.00417251 |
| tcfm_last2 | test_other | 42 | speaker_similarity | 2352 | 0.906706 | 0.903866 | 0.909178 |
| tcfm_last2 | test_other | 42 | word_substitution_rate | 2352 | 0.707204 | 0.697845 | 0.716239 |
| tcfm_last2 | test_other | 42 | word_deletion_rate | 2352 | 0.244257 | 0.2351 | 0.253447 |
| tcfm_last2 | test_other | 42 | word_insertion_rate | 2352 | 0.0856553 | 0.0629296 | 0.111534 |
| tcfm_last2 | test_other | 42 | genppl | 2329 | 1358.93 | 1014.83 | 1823.74 |
| tcfm_last2 | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.43189 | 9.15575 | 9.72184 |
| tcfm_last2 | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.11221 | 0.108584 | 0.115976 |
| tcfm_last2 | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.50738 | 1.45481 | 1.56283 |
| tcfm_last2 | test_other | 1234 | generation_collapse | 2352 | 0.0216837 | 0.0161565 | 0.0280612 |
| tcfm_last2 | test_other | 1234 | silence_ratio | 2352 | 0.350105 | 0.343215 | 0.357155 |
| tcfm_last2 | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0516367 | -0.0594951 | -0.0440468 |
| tcfm_last2 | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0110202 | -0.0128714 | -0.00915636 |
| tcfm_last2 | test_other | 1234 | speaker_similarity | 2352 | 0.906158 | 0.903888 | 0.908338 |
| tcfm_last2 | test_other | 1234 | word_substitution_rate | 2352 | 0.698046 | 0.689172 | 0.707099 |
| tcfm_last2 | test_other | 1234 | word_deletion_rate | 2352 | 0.25089 | 0.241994 | 0.259777 |
| tcfm_last2 | test_other | 1234 | word_insertion_rate | 2352 | 0.079677 | 0.0581284 | 0.10463 |
| tcfm_last2 | test_other | 1234 | genppl | 2344 | 1185.65 | 947.886 | 1484.31 |
| tcfm_last2 | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.3915 | 9.1261 | 9.66904 |
| tcfm_last2 | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.113852 | 0.110261 | 0.117628 |
| tcfm_last2 | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.53144 | 1.47948 | 1.584 |
| tcfm_last2 | test_other | 2026 | generation_collapse | 2352 | 0.0276361 | 0.021673 | 0.0344388 |
| tcfm_last2 | test_other | 2026 | silence_ratio | 2352 | 0.361543 | 0.35494 | 0.368329 |
| tcfm_last2 | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0422883 | -0.0500989 | -0.0345632 |
| tcfm_last2 | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.00879174 | -0.0106224 | -0.00701533 |
| tcfm_last2 | test_other | 2026 | speaker_similarity | 2352 | 0.908229 | 0.9059 | 0.910573 |
| tcfm_last2 | test_other | 2026 | word_substitution_rate | 2352 | 0.730879 | 0.722195 | 0.739293 |
| tcfm_last2 | test_other | 2026 | word_deletion_rate | 2352 | 0.218431 | 0.209673 | 0.22715 |
| tcfm_last2 | test_other | 2026 | word_insertion_rate | 2352 | 0.0852083 | 0.0680356 | 0.104716 |
| tcfm_last2 | test_other | 2026 | genppl | 2343 | 799.002 | 663.815 | 991.316 |
| tcfm_last2 | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.38954 | 9.11679 | 9.68206 |
| tcfm_last2 | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.113408 | 0.109748 | 0.11721 |
| tcfm_last2 | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.35584 | 1.31269 | 1.40127 |
| tcfm_last2_ce_only | test_clean | 42 | generation_collapse | 2577 | 0.00737291 | 0.00426853 | 0.0108653 |
| tcfm_last2_ce_only | test_clean | 42 | silence_ratio | 2577 | 0.324571 | 0.319121 | 0.329914 |
| tcfm_last2_ce_only | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.0286414 | -0.0344585 | -0.0228145 |
| tcfm_last2_ce_only | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.00611234 | -0.00746976 | -0.00489281 |
| tcfm_last2_ce_only | test_clean | 42 | speaker_similarity | 2577 | 0.915993 | 0.914402 | 0.917517 |
| tcfm_last2_ce_only | test_clean | 42 | word_substitution_rate | 2577 | 0.735319 | 0.727241 | 0.743635 |
| tcfm_last2_ce_only | test_clean | 42 | word_deletion_rate | 2577 | 0.205392 | 0.197583 | 0.213032 |
| tcfm_last2_ce_only | test_clean | 42 | word_insertion_rate | 2577 | 0.144152 | 0.109319 | 0.182111 |
| tcfm_last2_ce_only | test_clean | 42 | genppl | 2564 | 994.984 | 838.872 | 1174.15 |
| tcfm_last2_ce_only | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.73804 | 7.51086 | 7.98339 |
| tcfm_last2_ce_only | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103047 | 0.099885 | 0.106202 |
| tcfm_last2_ce_only | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.42889 | 1.3828 | 1.47384 |
| tcfm_last2_ce_only | test_clean | 1234 | generation_collapse | 2577 | 0.0104773 | 0.00659682 | 0.0143578 |
| tcfm_last2_ce_only | test_clean | 1234 | silence_ratio | 2577 | 0.327272 | 0.321599 | 0.33304 |
| tcfm_last2_ce_only | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.031516 | -0.0373789 | -0.0256158 |
| tcfm_last2_ce_only | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.0065016 | -0.00790434 | -0.00513494 |
| tcfm_last2_ce_only | test_clean | 1234 | speaker_similarity | 2577 | 0.913017 | 0.911308 | 0.914742 |
| tcfm_last2_ce_only | test_clean | 1234 | word_substitution_rate | 2577 | 0.737297 | 0.729062 | 0.745236 |
| tcfm_last2_ce_only | test_clean | 1234 | word_deletion_rate | 2577 | 0.204947 | 0.197562 | 0.212907 |
| tcfm_last2_ce_only | test_clean | 1234 | word_insertion_rate | 2577 | 0.160738 | 0.118861 | 0.209878 |
| tcfm_last2_ce_only | test_clean | 1234 | genppl | 2565 | 1620.69 | 996.731 | 2518.42 |
| tcfm_last2_ce_only | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.82796 | 7.59159 | 8.0676 |
| tcfm_last2_ce_only | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.102302 | 0.099123 | 0.105704 |
| tcfm_last2_ce_only | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.42178 | 1.37821 | 1.46754 |
| tcfm_last2_ce_only | test_clean | 2026 | generation_collapse | 2577 | 0.0124175 | 0.00853706 | 0.0166861 |
| tcfm_last2_ce_only | test_clean | 2026 | silence_ratio | 2577 | 0.333745 | 0.328332 | 0.339486 |
| tcfm_last2_ce_only | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.029726 | -0.0355326 | -0.0241274 |
| tcfm_last2_ce_only | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.00562276 | -0.00685933 | -0.00442406 |
| tcfm_last2_ce_only | test_clean | 2026 | speaker_similarity | 2577 | 0.915685 | 0.914097 | 0.917215 |
| tcfm_last2_ce_only | test_clean | 2026 | word_substitution_rate | 2577 | 0.759157 | 0.751114 | 0.766685 |
| tcfm_last2_ce_only | test_clean | 2026 | word_deletion_rate | 2577 | 0.181751 | 0.174214 | 0.188795 |
| tcfm_last2_ce_only | test_clean | 2026 | word_insertion_rate | 2577 | 0.154253 | 0.120117 | 0.194492 |
| tcfm_last2_ce_only | test_clean | 2026 | genppl | 2569 | 743.668 | 650.86 | 854.068 |
| tcfm_last2_ce_only | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.77513 | 7.54324 | 8.00759 |
| tcfm_last2_ce_only | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103652 | 0.100262 | 0.107081 |
| tcfm_last2_ce_only | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.29047 | 1.25025 | 1.32851 |
| tcfm_last2_ce_only | test_other | 42 | generation_collapse | 2352 | 0.0191327 | 0.0136054 | 0.025085 |
| tcfm_last2_ce_only | test_other | 42 | silence_ratio | 2352 | 0.348306 | 0.341961 | 0.354926 |
| tcfm_last2_ce_only | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0356372 | -0.0432321 | -0.0277013 |
| tcfm_last2_ce_only | test_other | 42 | speaker_1p0s_slope | 2352 | -0.007891 | -0.00955746 | -0.00621132 |
| tcfm_last2_ce_only | test_other | 42 | speaker_similarity | 2352 | 0.906997 | 0.904269 | 0.909418 |
| tcfm_last2_ce_only | test_other | 42 | word_substitution_rate | 2352 | 0.71111 | 0.702407 | 0.720388 |
| tcfm_last2_ce_only | test_other | 42 | word_deletion_rate | 2352 | 0.240842 | 0.232144 | 0.24976 |
| tcfm_last2_ce_only | test_other | 42 | word_insertion_rate | 2352 | 0.0825508 | 0.0585173 | 0.111566 |
| tcfm_last2_ce_only | test_other | 42 | genppl | 2329 | 1135.86 | 805.023 | 1733.44 |
| tcfm_last2_ce_only | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.40684 | 9.14031 | 9.69404 |
| tcfm_last2_ce_only | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.113025 | 0.109239 | 0.116518 |
| tcfm_last2_ce_only | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.53808 | 1.48331 | 1.59564 |
| tcfm_last2_ce_only | test_other | 1234 | generation_collapse | 2352 | 0.025085 | 0.0191327 | 0.0314626 |
| tcfm_last2_ce_only | test_other | 1234 | silence_ratio | 2352 | 0.354444 | 0.347368 | 0.361395 |
| tcfm_last2_ce_only | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.052786 | -0.06061 | -0.0449756 |
| tcfm_last2_ce_only | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.0108622 | -0.0126977 | -0.0091229 |
| tcfm_last2_ce_only | test_other | 1234 | speaker_similarity | 2352 | 0.90528 | 0.902828 | 0.907496 |
| tcfm_last2_ce_only | test_other | 1234 | word_substitution_rate | 2352 | 0.693119 | 0.684337 | 0.701756 |
| tcfm_last2_ce_only | test_other | 1234 | word_deletion_rate | 2352 | 0.258035 | 0.248895 | 0.266846 |
| tcfm_last2_ce_only | test_other | 1234 | word_insertion_rate | 2352 | 0.0792465 | 0.0566961 | 0.108672 |
| tcfm_last2_ce_only | test_other | 1234 | genppl | 2338 | 1126.86 | 920.588 | 1381.54 |
| tcfm_last2_ce_only | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.4014 | 9.11742 | 9.68788 |
| tcfm_last2_ce_only | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.111882 | 0.108274 | 0.115337 |
| tcfm_last2_ce_only | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.56245 | 1.51193 | 1.61491 |
| tcfm_last2_ce_only | test_other | 2026 | generation_collapse | 2352 | 0.0318878 | 0.025085 | 0.0395408 |
| tcfm_last2_ce_only | test_other | 2026 | silence_ratio | 2352 | 0.366413 | 0.359672 | 0.373006 |
| tcfm_last2_ce_only | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.047594 | -0.0552086 | -0.0394908 |
| tcfm_last2_ce_only | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.0102484 | -0.0119541 | -0.00856811 |
| tcfm_last2_ce_only | test_other | 2026 | speaker_similarity | 2352 | 0.907875 | 0.905499 | 0.910117 |
| tcfm_last2_ce_only | test_other | 2026 | word_substitution_rate | 2352 | 0.734466 | 0.7258 | 0.743021 |
| tcfm_last2_ce_only | test_other | 2026 | word_deletion_rate | 2352 | 0.215466 | 0.207048 | 0.224039 |
| tcfm_last2_ce_only | test_other | 2026 | word_insertion_rate | 2352 | 0.0831898 | 0.0665148 | 0.103645 |
| tcfm_last2_ce_only | test_other | 2026 | genppl | 2341 | 920.791 | 755.46 | 1132.34 |
| tcfm_last2_ce_only | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.39358 | 9.10324 | 9.67943 |
| tcfm_last2_ce_only | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112099 | 0.108435 | 0.115953 |
| tcfm_last2_ce_only | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.40235 | 1.35445 | 1.45156 |
| tcfm_last4 | test_clean | 42 | generation_collapse | 2577 | 0.00698487 | 0.00388048 | 0.0104773 |
| tcfm_last4 | test_clean | 42 | silence_ratio | 2577 | 0.322452 | 0.317011 | 0.327929 |
| tcfm_last4 | test_clean | 42 | speaker_1p0s_final_minus_initial | 2577 | -0.027958 | -0.0336939 | -0.0219459 |
| tcfm_last4 | test_clean | 42 | speaker_1p0s_slope | 2577 | -0.00554764 | -0.00679933 | -0.0043442 |
| tcfm_last4 | test_clean | 42 | speaker_similarity | 2577 | 0.915886 | 0.914268 | 0.917331 |
| tcfm_last4 | test_clean | 42 | word_substitution_rate | 2577 | 0.741567 | 0.733959 | 0.749619 |
| tcfm_last4 | test_clean | 42 | word_deletion_rate | 2577 | 0.199468 | 0.192001 | 0.206907 |
| tcfm_last4 | test_clean | 42 | word_insertion_rate | 2577 | 0.142625 | 0.109463 | 0.181716 |
| tcfm_last4 | test_clean | 42 | genppl | 2571 | 873.479 | 680.439 | 1132.94 |
| tcfm_last4 | test_clean | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.73924 | 7.50091 | 7.97905 |
| tcfm_last4 | test_clean | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103614 | 0.100564 | 0.107041 |
| tcfm_last4 | test_clean | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.43189 | 1.38876 | 1.4759 |
| tcfm_last4 | test_clean | 1234 | generation_collapse | 2577 | 0.0120295 | 0.00776096 | 0.016298 |
| tcfm_last4 | test_clean | 1234 | silence_ratio | 2577 | 0.326417 | 0.320733 | 0.332307 |
| tcfm_last4 | test_clean | 1234 | speaker_1p0s_final_minus_initial | 2577 | -0.0337911 | -0.0395641 | -0.0274345 |
| tcfm_last4 | test_clean | 1234 | speaker_1p0s_slope | 2577 | -0.00701316 | -0.00835004 | -0.00570223 |
| tcfm_last4 | test_clean | 1234 | speaker_similarity | 2577 | 0.913419 | 0.911645 | 0.915227 |
| tcfm_last4 | test_clean | 1234 | word_substitution_rate | 2577 | 0.734441 | 0.72644 | 0.742639 |
| tcfm_last4 | test_clean | 1234 | word_deletion_rate | 2577 | 0.205746 | 0.197845 | 0.21371 |
| tcfm_last4 | test_clean | 1234 | word_insertion_rate | 2577 | 0.140185 | 0.106837 | 0.177964 |
| tcfm_last4 | test_clean | 1234 | genppl | 2562 | 995.616 | 822.597 | 1221.65 |
| tcfm_last4 | test_clean | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.82382 | 7.5935 | 8.06293 |
| tcfm_last4 | test_clean | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.103343 | 0.100146 | 0.106705 |
| tcfm_last4 | test_clean | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.43977 | 1.39585 | 1.48529 |
| tcfm_last4 | test_clean | 2026 | generation_collapse | 2577 | 0.0112534 | 0.00737291 | 0.0155219 |
| tcfm_last4 | test_clean | 2026 | silence_ratio | 2577 | 0.335201 | 0.329466 | 0.340961 |
| tcfm_last4 | test_clean | 2026 | speaker_1p0s_final_minus_initial | 2577 | -0.0318719 | -0.0375199 | -0.0260087 |
| tcfm_last4 | test_clean | 2026 | speaker_1p0s_slope | 2577 | -0.0063267 | -0.00771536 | -0.00504078 |
| tcfm_last4 | test_clean | 2026 | speaker_similarity | 2577 | 0.915508 | 0.913829 | 0.917152 |
| tcfm_last4 | test_clean | 2026 | word_substitution_rate | 2577 | 0.754409 | 0.746513 | 0.762268 |
| tcfm_last4 | test_clean | 2026 | word_deletion_rate | 2577 | 0.185282 | 0.177834 | 0.192605 |
| tcfm_last4 | test_clean | 2026 | word_insertion_rate | 2577 | 0.150515 | 0.117843 | 0.188972 |
| tcfm_last4 | test_clean | 2026 | genppl | 2566 | 898.896 | 722.128 | 1128.45 |
| tcfm_last4 | test_clean | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2577 | 7.80158 | 7.56691 | 8.04193 |
| tcfm_last4 | test_clean | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2577 | 0.102345 | 0.0991063 | 0.105815 |
| tcfm_last4 | test_clean | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2577 | 1.35622 | 1.31466 | 1.39463 |
| tcfm_last4 | test_other | 42 | generation_collapse | 2352 | 0.0204082 | 0.014881 | 0.0259354 |
| tcfm_last4 | test_other | 42 | silence_ratio | 2352 | 0.349883 | 0.343573 | 0.356588 |
| tcfm_last4 | test_other | 42 | speaker_1p0s_final_minus_initial | 2352 | -0.0414762 | -0.0489466 | -0.0339708 |
| tcfm_last4 | test_other | 42 | speaker_1p0s_slope | 2352 | -0.00809561 | -0.00980319 | -0.00632642 |
| tcfm_last4 | test_other | 42 | speaker_similarity | 2352 | 0.906187 | 0.903368 | 0.908791 |
| tcfm_last4 | test_other | 42 | word_substitution_rate | 2352 | 0.709095 | 0.700098 | 0.718559 |
| tcfm_last4 | test_other | 42 | word_deletion_rate | 2352 | 0.241991 | 0.233498 | 0.251106 |
| tcfm_last4 | test_other | 42 | word_insertion_rate | 2352 | 0.0799931 | 0.0602551 | 0.103455 |
| tcfm_last4 | test_other | 42 | genppl | 2330 | 1453.83 | 892.824 | 2444.16 |
| tcfm_last4 | test_other | 42 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.44112 | 9.15851 | 9.72182 |
| tcfm_last4 | test_other | 42 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.114061 | 0.110208 | 0.117852 |
| tcfm_last4 | test_other | 42 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.53931 | 1.48018 | 1.59303 |
| tcfm_last4 | test_other | 1234 | generation_collapse | 2352 | 0.0246599 | 0.0187075 | 0.0310374 |
| tcfm_last4 | test_other | 1234 | silence_ratio | 2352 | 0.352355 | 0.34539 | 0.35939 |
| tcfm_last4 | test_other | 1234 | speaker_1p0s_final_minus_initial | 2352 | -0.0496584 | -0.0573341 | -0.041575 |
| tcfm_last4 | test_other | 1234 | speaker_1p0s_slope | 2352 | -0.00955575 | -0.0112172 | -0.00788398 |
| tcfm_last4 | test_other | 1234 | speaker_similarity | 2352 | 0.905269 | 0.902653 | 0.907728 |
| tcfm_last4 | test_other | 1234 | word_substitution_rate | 2352 | 0.698344 | 0.689426 | 0.708104 |
| tcfm_last4 | test_other | 1234 | word_deletion_rate | 2352 | 0.251544 | 0.242635 | 0.26064 |
| tcfm_last4 | test_other | 1234 | word_insertion_rate | 2352 | 0.0775007 | 0.0566566 | 0.104025 |
| tcfm_last4 | test_other | 1234 | genppl | 2341 | 1484.95 | 1051.61 | 2019.17 |
| tcfm_last4 | test_other | 1234 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.37975 | 9.09866 | 9.68259 |
| tcfm_last4 | test_other | 1234 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112405 | 0.10865 | 0.116291 |
| tcfm_last4 | test_other | 1234 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.53788 | 1.48805 | 1.59105 |
| tcfm_last4 | test_other | 2026 | generation_collapse | 2352 | 0.0289116 | 0.022534 | 0.0361395 |
| tcfm_last4 | test_other | 2026 | silence_ratio | 2352 | 0.362399 | 0.355409 | 0.369404 |
| tcfm_last4 | test_other | 2026 | speaker_1p0s_final_minus_initial | 2352 | -0.0402921 | -0.0479876 | -0.0327051 |
| tcfm_last4 | test_other | 2026 | speaker_1p0s_slope | 2352 | -0.00876113 | -0.0103747 | -0.00711677 |
| tcfm_last4 | test_other | 2026 | speaker_similarity | 2352 | 0.907205 | 0.904733 | 0.909529 |
| tcfm_last4 | test_other | 2026 | word_substitution_rate | 2352 | 0.729518 | 0.720373 | 0.738296 |
| tcfm_last4 | test_other | 2026 | word_deletion_rate | 2352 | 0.219027 | 0.210602 | 0.227359 |
| tcfm_last4 | test_other | 2026 | word_insertion_rate | 2352 | 0.0937706 | 0.0734471 | 0.118748 |
| tcfm_last4 | test_other | 2026 | genppl | 2339 | 1276.88 | 724.713 | 2296.06 |
| tcfm_last4 | test_other | 2026 | boundary_200ms_logmel_window_l2_distance_to_natural_mean | 2352 | 9.40258 | 9.11139 | 9.70598 |
| tcfm_last4 | test_other | 2026 | boundary_200ms_wavlm_cosine_distance_distance_to_natural_mean | 2352 | 0.112672 | 0.108996 | 0.116327 |
| tcfm_last4 | test_other | 2026 | wavlm_acceleration_p95_distance_to_natural_mean | 2352 | 1.36481 | 1.31666 | 1.41006 |

## Distribution-Level FSD

| method | split | training_seed | representation | n | fsd |
| --- | --- | --- | --- | --- | --- |
| base | test_clean | 0 | wavlm | 2577 | 3.28455 |
| base | test_clean | 0 | emotion2vec | 2577 | 10.1152 |
| base | test_other | 0 | wavlm | 2352 | 4.02046 |
| base | test_other | 0 | emotion2vec | 2352 | 12.6293 |
| cfm_full_flowhead | test_clean | 42 | wavlm | 2577 | 2.8431 |
| cfm_full_flowhead | test_clean | 42 | emotion2vec | 2577 | 12.3047 |
| cfm_full_flowhead | test_clean | 1234 | wavlm | 2577 | 2.73695 |
| cfm_full_flowhead | test_clean | 1234 | emotion2vec | 2577 | 11.7624 |
| cfm_full_flowhead | test_clean | 2026 | wavlm | 2577 | 2.82662 |
| cfm_full_flowhead | test_clean | 2026 | emotion2vec | 2577 | 12.0254 |
| cfm_full_flowhead | test_other | 42 | wavlm | 2352 | 4.15141 |
| cfm_full_flowhead | test_other | 42 | emotion2vec | 2352 | 16.1598 |
| cfm_full_flowhead | test_other | 1234 | wavlm | 2352 | 3.78164 |
| cfm_full_flowhead | test_other | 1234 | emotion2vec | 2352 | 14.9397 |
| cfm_full_flowhead | test_other | 2026 | wavlm | 2352 | 3.50811 |
| cfm_full_flowhead | test_other | 2026 | emotion2vec | 2352 | 12.1467 |
| tcfm_adapter | test_clean | 42 | wavlm | 2577 | 2.6111 |
| tcfm_adapter | test_clean | 42 | emotion2vec | 2577 | 10.1229 |
| tcfm_adapter | test_clean | 1234 | wavlm | 2577 | 2.60276 |
| tcfm_adapter | test_clean | 1234 | emotion2vec | 2577 | 8.9593 |
| tcfm_adapter | test_clean | 2026 | wavlm | 2577 | 2.63066 |
| tcfm_adapter | test_clean | 2026 | emotion2vec | 2577 | 9.70167 |
| tcfm_adapter | test_other | 42 | wavlm | 2352 | 3.21081 |
| tcfm_adapter | test_other | 42 | emotion2vec | 2352 | 11.9383 |
| tcfm_adapter | test_other | 1234 | wavlm | 2352 | 3.22308 |
| tcfm_adapter | test_other | 1234 | emotion2vec | 2352 | 11.2945 |
| tcfm_adapter | test_other | 2026 | wavlm | 2352 | 3.23751 |
| tcfm_adapter | test_other | 2026 | emotion2vec | 2352 | 11.4113 |
| tcfm_full_flowhead | test_clean | 42 | wavlm | 2577 | 2.74755 |
| tcfm_full_flowhead | test_clean | 42 | emotion2vec | 2577 | 12.1154 |
| tcfm_full_flowhead | test_clean | 1234 | wavlm | 2577 | 2.71561 |
| tcfm_full_flowhead | test_clean | 1234 | emotion2vec | 2577 | 11.1728 |
| tcfm_full_flowhead | test_clean | 2026 | wavlm | 2577 | 2.54805 |
| tcfm_full_flowhead | test_clean | 2026 | emotion2vec | 2577 | 10.7547 |
| tcfm_full_flowhead | test_other | 42 | wavlm | 2352 | 3.94562 |
| tcfm_full_flowhead | test_other | 42 | emotion2vec | 2352 | 12.2692 |
| tcfm_full_flowhead | test_other | 1234 | wavlm | 2352 | 3.63364 |
| tcfm_full_flowhead | test_other | 1234 | emotion2vec | 2352 | 12.0533 |
| tcfm_full_flowhead | test_other | 2026 | wavlm | 2352 | 3.4743 |
| tcfm_full_flowhead | test_other | 2026 | emotion2vec | 2352 | 9.47123 |
| tcfm_full_transformer | test_clean | 42 | wavlm | 2577 | 2.24128 |
| tcfm_full_transformer | test_clean | 42 | emotion2vec | 2577 | 8.44868 |
| tcfm_full_transformer | test_clean | 1234 | wavlm | 2577 | 2.58867 |
| tcfm_full_transformer | test_clean | 1234 | emotion2vec | 2577 | 8.51503 |
| tcfm_full_transformer | test_clean | 2026 | wavlm | 2577 | 2.57028 |
| tcfm_full_transformer | test_clean | 2026 | emotion2vec | 2577 | 8.60206 |
| tcfm_full_transformer | test_other | 42 | wavlm | 2352 | 3.09489 |
| tcfm_full_transformer | test_other | 42 | emotion2vec | 2352 | 9.19524 |
| tcfm_full_transformer | test_other | 1234 | wavlm | 2352 | 3.42234 |
| tcfm_full_transformer | test_other | 1234 | emotion2vec | 2352 | 10.6137 |
| tcfm_full_transformer | test_other | 2026 | wavlm | 2352 | 3.41853 |
| tcfm_full_transformer | test_other | 2026 | emotion2vec | 2352 | 8.56305 |
| tcfm_last1 | test_clean | 42 | wavlm | 2577 | 2.18272 |
| tcfm_last1 | test_clean | 42 | emotion2vec | 2577 | 7.99198 |
| tcfm_last1 | test_clean | 1234 | wavlm | 2577 | 2.6417 |
| tcfm_last1 | test_clean | 1234 | emotion2vec | 2577 | 8.84666 |
| tcfm_last1 | test_clean | 2026 | wavlm | 2577 | 2.54537 |
| tcfm_last1 | test_clean | 2026 | emotion2vec | 2577 | 8.33396 |
| tcfm_last1 | test_other | 42 | wavlm | 2352 | 3.21741 |
| tcfm_last1 | test_other | 42 | emotion2vec | 2352 | 9.98492 |
| tcfm_last1 | test_other | 1234 | wavlm | 2352 | 3.4172 |
| tcfm_last1 | test_other | 1234 | emotion2vec | 2352 | 10.4134 |
| tcfm_last1 | test_other | 2026 | wavlm | 2352 | 3.32633 |
| tcfm_last1 | test_other | 2026 | emotion2vec | 2352 | 8.94793 |
| tcfm_last2 | test_clean | 42 | wavlm | 2577 | 2.2279 |
| tcfm_last2 | test_clean | 42 | emotion2vec | 2577 | 7.61841 |
| tcfm_last2 | test_clean | 1234 | wavlm | 2577 | 2.78334 |
| tcfm_last2 | test_clean | 1234 | emotion2vec | 2577 | 8.80074 |
| tcfm_last2 | test_clean | 2026 | wavlm | 2577 | 2.65184 |
| tcfm_last2 | test_clean | 2026 | emotion2vec | 2577 | 8.26124 |
| tcfm_last2 | test_other | 42 | wavlm | 2352 | 3.06492 |
| tcfm_last2 | test_other | 42 | emotion2vec | 2352 | 9.45781 |
| tcfm_last2 | test_other | 1234 | wavlm | 2352 | 3.41338 |
| tcfm_last2 | test_other | 1234 | emotion2vec | 2352 | 9.70395 |
| tcfm_last2 | test_other | 2026 | wavlm | 2352 | 3.28783 |
| tcfm_last2 | test_other | 2026 | emotion2vec | 2352 | 8.53689 |
| tcfm_last2_ce_only | test_clean | 42 | wavlm | 2577 | 2.21983 |
| tcfm_last2_ce_only | test_clean | 42 | emotion2vec | 2577 | 8.03744 |
| tcfm_last2_ce_only | test_clean | 1234 | wavlm | 2577 | 2.68415 |
| tcfm_last2_ce_only | test_clean | 1234 | emotion2vec | 2577 | 8.47901 |
| tcfm_last2_ce_only | test_clean | 2026 | wavlm | 2577 | 2.54885 |
| tcfm_last2_ce_only | test_clean | 2026 | emotion2vec | 2577 | 8.21793 |
| tcfm_last2_ce_only | test_other | 42 | wavlm | 2352 | 3.08358 |
| tcfm_last2_ce_only | test_other | 42 | emotion2vec | 2352 | 9.8366 |
| tcfm_last2_ce_only | test_other | 1234 | wavlm | 2352 | 3.62978 |
| tcfm_last2_ce_only | test_other | 1234 | emotion2vec | 2352 | 10.7958 |
| tcfm_last2_ce_only | test_other | 2026 | wavlm | 2352 | 3.39262 |
| tcfm_last2_ce_only | test_other | 2026 | emotion2vec | 2352 | 9.48494 |
| tcfm_last4 | test_clean | 42 | wavlm | 2577 | 2.19231 |
| tcfm_last4 | test_clean | 42 | emotion2vec | 2577 | 8.17782 |
| tcfm_last4 | test_clean | 1234 | wavlm | 2577 | 2.69245 |
| tcfm_last4 | test_clean | 1234 | emotion2vec | 2577 | 8.75535 |
| tcfm_last4 | test_clean | 2026 | wavlm | 2577 | 2.62861 |
| tcfm_last4 | test_clean | 2026 | emotion2vec | 2577 | 8.31338 |
| tcfm_last4 | test_other | 42 | wavlm | 2352 | 3.19661 |
| tcfm_last4 | test_other | 42 | emotion2vec | 2352 | 9.85197 |
| tcfm_last4 | test_other | 1234 | wavlm | 2352 | 3.41666 |
| tcfm_last4 | test_other | 1234 | emotion2vec | 2352 | 9.75083 |
| tcfm_last4 | test_other | 2026 | wavlm | 2352 | 3.34466 |
| tcfm_last4 | test_other | 2026 | emotion2vec | 2352 | 9.36908 |

Open-ended suffix-reference WER/CER are agreement diagnostics, not general intelligibility measures. Controlled WER/CER are interpreted only under fixed ground-truth future semantic conditions.
