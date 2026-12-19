/** Typed views of TikTok responses. Other native fields remain in the JSON. */
import type { Json } from "./errors";
type Data = Record<string, Json>;
type Id = string | number;
export type Response = Data & {
  status_code?: number;
  status_msg?: string;
  extra?: Data;
  log_pb?: Data;
};
export type Paging = Response & {
  cursor?: Id | null;
  min_cursor?: Id;
  max_cursor?: Id;
  min_time?: Id;
  max_time?: Id;
  has_more?: boolean | number;
};
export type Creator = Data & {
  uid?: string;
  sec_uid?: string;
  unique_id?: string;
  nickname?: string;
  signature?: string;
  region?: string;
  account_region?: string;
  room_id?: Id;
  follower_count?: number;
  following_count?: number;
  aweme_count?: number;
  verified?: boolean;
};
/** Profile sections vary with the public information available. */
export type User = Response & {
  common?: Data;
  header?: Data;
  nav_bar?: Data;
  profile_tab?: Data;
};
/** Check status_code for hidden lists before counting results. */
export type Users = Paging & {
  followers?: Creator[] | null;
  followings?: Creator[] | null;
  users?: Creator[] | null;
};
export type Statistics = Data & {
  play_count?: number;
  digg_count?: number;
  comment_count?: number;
  share_count?: number;
  collect_count?: number;
};
export type Sound = Data & {
  sec_uid?: string;
  title?: string;
  author?: string;
  album?: string;
  audition_duration?: number;
  artists?: Data[];
  binded_challenge_id?: Id;
};
export type Clip = Data & {
  aweme_id?: string;
  desc?: string;
  region?: string;
  create_time?: number;
  author?: Creator;
  statistics?: Statistics;
  music?: Sound;
  video?: Data;
};
export type Post = Response & {
  aweme_detail?: Clip;
};
/** Private likes can return status_code 7 without an aweme_list. */
export type Posts = Paging & {
  aweme_list?: Clip[] | null;
};
export type StoryList = Data & {
  all_viewed?: boolean;
  current_position?: number;
  has_more_after?: boolean;
  has_more_before?: boolean;
  max_cursor?: Id;
  min_cursor?: Id;
  stories?: Clip[] | null;
  total_count?: number;
};
export type Stories = Response & {
  user_story?: StoryList | null;
};
export type Playlist = Data & {
  mix_id?: string;
  name?: string;
  icon?: Data;
  statistic?: Data;
  status?: Data;
  mix_type?: number;
  last_add_video_timestamp?: number;
};
export type Playlists = Paging & {
  mix_list?: Playlist[] | null;
};
export type Drama = Data & {
  collection_id?: Id;
  title?: string;
  category?: number;
  cover?: Data;
  full_video_ids?: Id[];
  num_videos?: number;
  num_watched?: number;
  is_limited_free?: boolean;
};
export type Dramas = Paging & {
  collection_list?: Drama[] | null;
};
export type Comment = Data & {
  cid?: string;
  aweme_id?: string;
  text?: string;
  user?: Creator;
  create_time?: number;
  digg_count?: number;
  reply_comment_total?: number;
  author_pin?: boolean;
  comment_language?: string;
};
export type Comments = Paging & {
  comments?: Comment[] | null;
  total?: number;
  has_filtered_comments?: boolean;
};
export type Music = Response & {
  music_info?: Sound;
};
export type Challenge = Data & {
  cid?: string;
  cha_name?: string;
  desc?: string;
  author?: Creator;
  is_commerce?: boolean;
  hashtag_profile?: string;
};
export type Hashtag = Response & {
  ch_info?: Challenge;
};
export type Room = Data & {
  id?: Id;
  id_str?: string;
  owner?: Creator;
  status?: number;
  user_count?: number;
  title?: string;
  hashtag?: Data;
  stats?: Data;
};
export type Live = Response & {
  data?: Room;
  room?: Room;
  room_id?: Id;
};
export type Anchor = Data & {
  owner_user_info?: Creator;
  live_info?: Json;
  extra?: Json;
};
export type SearchHit = Data & {
  type?: number | string;
  doc_id?: Id;
  doc_type?: number;
  aweme_info?: Clip;
  search_aweme_info?: Data;
  card_profile?: Data;
  anchor?: Anchor;
};
export type Suggestion = Data & {
  content?: string;
  sug_type?: string;
  word_record?: Data;
  highlight_pos?: Json[];
  pos?: Json[];
  rich_sug_sec_pos?: string | null;
};
export type SearchPage = Paging & {
  keyword?: string;
  search_id?: string | null;
  type?: string;
};
export type Search = SearchPage & {
  results?: SearchHit[];
};
export type Suggestions = SearchPage & {
  results?: Suggestion[];
};
